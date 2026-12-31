"""The knight: every function of him, written from the numbers.

One marker, `kd_root`, is where he is and which way he faces; everything drawn is put to it each tick. A move is a clip: poses at ticks, how he
turns and goes meanwhile, and the ticks at which the weapon hurts. The weapon hurts at points taken along the very shaft that is drawn, between one
tick's pose and the next, and against the place his body is drawn at, which is `SEEN_LATE` ticks behind the marker."""
import json
import math
import os
import shutil

import fk
import knight_numbers as N
from documents import ARENA, CAMP, CAMPED, FIELD, NAME, NOOK, ROOT

OUT = os.path.join(ROOT, "content", "function", "knight")
FILES = {}
WOUNDS = set()
ONE = ",limit=1,sort=arbitrary]"
E = {"root": "@e[type=minecraft:marker,tag=kd_root" + ONE, "beat": "@e[type=minecraft:marker,tag=kd_beat" + ONE, "aim": "@e[type=minecraft:marker,tag=kd_aim" + ONE,
     "mark": "@e[type=minecraft:marker,tag=kd_mark" + ONE, "rider": "@e[type=minecraft:armor_stand,tag=kd_rider" + ONE, "horse": "@e[type=minecraft:horse,tag=kd_horse" + ONE, "rearer": "@e[type=minecraft:horse,tag=kd_rearer" + ONE,
     "weapon": "@e[type=minecraft:item_display,tag=kd_weapon" + ONE, "flesh": "@e[tag=kd_flesh,type=!minecraft:player]", "live": "@a[tag=kd_live]", "prey": "@a[tag=kd_prey,limit=1]"}
SEEN = "@e[type=minecraft:marker,tag=kd_seen%d" % N.SEEN_LATE + ONE if N.SEEN_LATE else E["root"]


PARK = "execute positioned {{pos:" + ARENA + "}} run tp @e[tag=%s,type=!minecraft:player] ~ ~-30 ~"   # out of sight under the field; nothing of his is ever killed, since a killed body falls over and smokes


def f(x):
    s = ("%.4f" % x).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def own(name):
    return "{{own:knight/%s}}" % name


def call(name):
    return "function " + own(name)


def flat(lines):
    return [x for l in lines for x in ([l] if isinstance(l, str) else flat(l))]


def fn(name, *lines):
    FILES.setdefault(name, []).extend(flat(lines))
    return call(name)


def sound(name, volume=1.0, pitch=1.0, at="root"):
    return "execute at %s run playsound minecraft:%s hostile @a ~ ~1 ~ %s %s" % (E[at], name, f(volume), f(pitch))


def at_t(t, *cmds):
    when = "%d" % t if isinstance(t, int) else "%d..%d" % t
    return ["execute if score #t kd matches %s run %s" % (when, c) for c in flat(cmds)]


# ---------------------------------------------------------------- poses

def pose(arm, wpn, left=(10, -45), head=(0, 0), legs=None, lift=None, ahead=0.0, twist=0.0, grip=None):
    return {"arm": arm, "wpn": wpn, "left": left, "head": head, "legs": legs or SADDLE, "lift": UP if lift is None else lift, "ahead": ahead, "twist": twist, "grip": N.WEAPON_GRIP if grip is None else grip}


SADDLE = (-38, 24, -38, -24)          # right leg forward and out, left leg forward and out
UP = 1.5 * N.HORSE_SIZE - 0.72 * N.RIDER_SIZE + 0.04   # the stand's feet, so that his hips are on the horse's back


def mix(a, b, u):
    if isinstance(a, tuple):
        return tuple(mix(x, y, u) for x, y in zip(a, b))
    return a + (b - a) * u


EASE = {"lin": lambda u: u, "out": lambda u: 1 - (1 - u) ** 2.2, "in": lambda u: u ** 1.8, "soft": lambda u: u * u * (3 - 2 * u)}


def play(keys, t):
    """The pose at tick `t` of keys [(tick, pose, ease of the way to it)]; two keys at one tick are one pose said two ways."""
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a, _), (t1, b, e) in zip(keys, keys[1:]):
        if t0 < t <= t1:
            u = EASE[e]((t - t0) / (t1 - t0))
            return {k: mix(a[k], b[k], u) for k in a}
    return keys[-1][1]


def drawn(p):
    """The shoulder-high truth of a pose: his arm's turns, his hand and the weapon's direction, in the root's frame once `twist`, `lift` and `ahead` are added."""
    arm = fk.limb(fk.ray(*p["arm"]))
    hand = tuple(c * N.RIDER_SIZE for c in fk.hand(arm))
    return arm, hand, fk.ray(*p["wpn"])


def on_weapon(p, s):
    """The point `s` blocks past his hand along the weapon, in the root's frame."""
    _, h, d = drawn(p)
    x, y, z = (h[i] + d[i] * s for i in range(3))
    a = math.radians(p["twist"])
    return x * math.cos(a) - z * math.sin(a), y + p["lift"], x * math.sin(a) + z * math.cos(a) + p["ahead"]


def show(name, p):
    arm, hand, d = drawn(p)
    if p["left"] == "haft":
        raise ValueError(name)
    left = fk.limb(fk.ray(*p["left"]))
    r, ro, l, lo = p["legs"]
    vec = lambda v: "[%s]" % ",".join(f(c) + "f" for c in v)
    q = fk.lay(d)
    mid = [hand[i] + d[i] * (N.WEAPON_LENGTH / 2 - p["grip"]) for i in range(3)]
    k = N.WEAPON_LENGTH / math.sqrt(2)
    turn = "~%s 0" % (f(p["twist"]) if abs(p["twist"]) > 1e-3 else "")
    return fn(name,
              "tp %s ^ ^%s ^%s %s" % (E["rider"], f(p["lift"]), f(p["ahead"]), turn),
              "data modify entity %s Pose set value {Head:%s,Body:[0f,0f,0f],RightArm:%s,LeftArm:%s,RightLeg:%s,LeftLeg:%s}" % (
                  E["rider"], vec((*p["head"], 0)), vec(arm), vec(left), vec((r, 0, ro)), vec((l, 0, lo))),
              "rotate %s %s" % (E["weapon"], turn),
              "data modify entity %s transformation set value {translation:%s,left_rotation:%s,scale:%s,right_rotation:[0f,0f,0f,1f]}" % (E["weapon"], vec(mid), vec(q), vec((k, k, k * 0.8))))


def showing(name):
    return "execute at %s run function %s" % (E["root"], own(name))


# ---------------------------------------------------------------- what hurts

def touch(point, half, then):
    """Runs `then` if this player's body comes within `half` of a point in the drawn body's frame (a cube about it)."""
    x, y, z = point
    a, b = half, 1 - 2 * half
    return "execute positioned ^%s ^%s ^%s positioned ~-%s ~-%s ~-%s if entity @s[dx=0,dy=0,dz=0] positioned ~-%s ~-%s ~-%s if entity @s[dx=0,dy=0,dz=0] run return run %s" % (
        f(x), f(y), f(z), f(a), f(a), f(a), f(b), f(b), f(b), then)


LIGHT, HEAVY, THROUGH = "light", "heavy", "through"   # what a raised shield does to a blow: stops it whole, stops a share of it, nothing


def blow(name, damage, kind):
    """What a player the blow touches gets, once a blow; a raised shield does its part when he who holds it is turned to the knight."""
    held = 0 if kind == LIGHT else max(1, round(damage * (1 - N.SHIELD_STOPS_HEAVY)))
    WOUNDS.update((damage, held) if kind != THROUGH else (damage,))
    front = [] if kind == THROUGH else ["execute if score @s kd_guard matches 1 at @s rotated ~ 0 positioned ^ ^ ^64 if entity %s run return run %s" % (SEEN[:-1] + ",distance=..64]", fn(
        "blow/%s_held" % name, "scoreboard players set @s kd_wound %d" % held, "scoreboard players add #held kd 1",
        "execute at @s run playsound minecraft:item.shield.block player @a ~ ~1 ~ 1 %s" % ("0.7" if held else "1"),
        "execute at @s rotated ~ 0 run particle minecraft:crit ^ ^1.2 ^0.6 0.2 0.3 0.2 0.3 %d" % (12 if held else 6)))]
    return fn("blow/" + name, "tag @s add kd_hit", front, "scoreboard players add #hits kd 1", "scoreboard players set @s kd_wound %d" % damage,
              "execute at @s run playsound minecraft:entity.player.attack.%s hostile @a ~ ~1 ~ 1 0.8" % ("crit" if damage >= 9 else "strong"),
              "execute at @s run particle minecraft:crit ~ ~0.8 ~ 0.3 0.3 0.3 0.4 %d" % damage)


def on_the_ground(name, then):
    """`then` for a player whose feet are no higher than `RING_JUMP`."""
    return fn("low/" + name, "scoreboard players add @s kd_high 0", "execute if score @s kd_high matches ..%d run %s" % (round(N.RING_JUMP * 100), then))


def ask():
    """Begins to watch whether a shield goes up; what is seen holds until the next blow asks."""
    return call("ask")


def shields():
    """The game tells a pack that a shield is up through an advancement, and an advancement tells a thing once; so there are many, and each question uses the next."""
    fn("ask", "scoreboard players set @a[tag=kd_live] kd_guard 0", "scoreboard players add @a[tag=kd_live] kd_slot 0",
       "execute as @a[tag=kd_live] run scoreboard players operation @s kd_ask = @s kd_slot")
    fn("shield", "scoreboard players set @s kd_guard 1", "scoreboard players add @s kd_slot 1", "scoreboard players set @s kd_ask -1")
    for k in range(N.SHIELD_COUNT):
        path = os.path.join(ROOT, "content", "advancement", "knight", "shield_%d.json" % k)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as h:
            json.dump({"criteria": {"up": {"trigger": "minecraft:using_item", "conditions": {"item": {"items": "minecraft:shield"}, "player": [
                {"condition": "minecraft:entity_scores", "entity": "this", "scores": {"kd_ask": k}}]}}}, "rewards": {"function": "{{own:knight/shield}}"}}, h)
            h.write("\n")


def strike(clip, t, points, half, hurts):
    """At tick `t` of a clip every player still untouched by this blow is held against the points."""
    name = "hurt/%s_%d" % (clip, t)
    fn(name, [touch(p, half, hurts) for p in points])
    return at_t(t, "execute at %s as @a[tag=kd_live,tag=!kd_hit,distance=..9] run function %s" % (SEEN, own(name)))


def swept(keys, t, steps, grip):
    """Points along the hurting part of the weapon at `steps` moments between tick t-1 and tick t."""
    reach = N.WEAPON_LENGTH - grip
    n = max(2, math.ceil((reach - N.BLADE_FROM) / 0.55) + 1)
    out = []
    for i in range(steps):
        p = play(keys, t - 1 + (i + 1) / steps)
        out += [on_weapon(p, N.BLADE_FROM + (reach - N.BLADE_FROM) * j / (n - 1)) for j in range(n)]
    return [p for p in out if p[1] > -0.4]


# ---------------------------------------------------------------- turning and going

def turn(rate, offset=0):
    """Turns the root toward its prey (or `offset` degrees beyond it) by at most `rate`; leaves what is left to turn, in tenths, in #off."""
    name = "turn_%s_%s" % (f(rate).replace(".", "_"), f(offset).replace("-", "m"))
    if name not in FILES:
        r = E["root"]
        fn(name,
           "execute at %s facing entity %s feet run tp %s ~ ~ ~ ~%s 0" % (r, E["prey"], E["aim"], f(offset) if offset else ""),
           "execute store result score #off kd run data get entity %s Rotation[0] 10" % E["aim"],
           "execute store result score #yaw kd run data get entity %s Rotation[0] 10" % r,
           "scoreboard players operation #off kd -= #yaw kd",
           "scoreboard players add #off kd 5400",
           "scoreboard players operation #off kd %= #3600 kd",
           "scoreboard players remove #off kd 1800",
           "execute if score #off kd matches %d..%d rotated as %s run return run rotate %s ~ 0" % (-rate * 10, rate * 10, E["aim"], r),
           "execute if score #off kd matches 1.. rotated as %s run return run rotate %s ~%s 0" % (r, r, f(rate)),
           "execute rotated as %s run rotate %s ~-%s 0" % (r, r, f(rate)))
    return call(name)


def go(speed):
    return "execute as %s at @s run tp @s ^ ^ ^%s" % (E["root"], f(speed))


def ring_of(r, n, what, y=0.1):
    return ["particle %s ~%s ~%s ~%s 0 0 0 0 1 force" % (what, f(r * math.cos(2 * math.pi * i / n)), f(y), f(r * math.sin(2 * math.pi * i / n))) for i in range(n)]


REACH = "minecraft:dust{color:[1.0,0.35,0.1],scale:1.6}"

# ---------------------------------------------------------------- states

STATES = ["patrol", "notice", "ride", "charge_wind", "charge_run", "charge_past", "wheel", "sweep", "cleave", "rear", "ride_off",
          "thrown", "walk", "chain", "heavy", "leap", "dead"]
NUM = {s: i for i, s in enumerate(STATES)}


def enter(state, *more):
    name = "go/" + state
    if name not in FILES:
        fn(name, "scoreboard players set #state kd %d" % NUM[state], "scoreboard players set #t kd 0", "tag @a remove kd_hit", *more)
    return call(name)


def state(name, *lines):
    fn("do/" + name, *lines)


def poses(clip, keys, first, last):
    out = []
    for t in range(first, last + 1):
        show("pose/%s_%d" % (clip, t), play(keys, t))
        out += at_t(t, showing("pose/%s_%d" % (clip, t)))
    return out


def loop(name, frames):
    """A standing pose that moves a little: shown by #t, round and round."""
    n = len(frames)
    lines = ["scoreboard players operation #c kd = #t kd", "scoreboard players set #n kd %d" % n, "scoreboard players operation #c kd %= #n kd"]
    for i, p in enumerate(frames):
        show("pose/%s_%d" % (name, i), p)
        lines.append("execute if score #c kd matches %d run return run %s" % (i, showing("pose/%s_%d" % (name, i))))
    return fn("loop/" + name, lines)


def hooves(every, volume, pitch):
    return ["scoreboard players operation #c kd = #t kd", "scoreboard players set #n kd %d" % every, "scoreboard players operation #c kd %= #n kd",
            "execute if score #c kd matches 0 run " + sound("entity.horse.gallop", volume, pitch)]


def rear_up(who, base=2.0):
    """The horse goes up. Nothing in the game asks it to but pain, and only one hurt in three, so it gets many, each a hair worse than the last, in one tick."""
    name = "up/%s_%d" % (who, base * 10)
    if name not in FILES:
        fn(name, ["damage %s %s minecraft:generic" % (E[who], f(base + 0.01 + i * 0.01)) for i in range(24)])
    return call(name)


def swap(rearing):
    """A first hurt paints a horse red, the ones after it do not. So a second horse, tiny inside the first, takes the first hurt, and the two change sizes."""
    big, small = ("rearer", "horse") if rearing else ("horse", "rearer")
    return ["attribute %s minecraft:scale base set %s" % (E[big], f(N.HORSE_SIZE)), "attribute %s minecraft:scale base set 0.0625" % E[small]]


def mounted():
    carry = pose((25, -40), (10, 78))
    bob = lambda n, d: [pose((25, -40 + d * math.sin(2 * math.pi * i / n)), (10, 78 + d * math.sin(2 * math.pi * i / n + 1)), lift=UP + 0.012 * d * math.sin(4 * math.pi * i / n)) for i in range(n)]
    amble, canter = loop("amble", bob(20, 2)), loop("canter", bob(12, 5))
    wheel_rate = math.degrees(N.BEAT_SPEED / N.BEAT_RADIUS)

    state("patrol", "execute as %s at @s run tp @s ^ ^ ^%s ~%s 0" % (E["root"], f(N.BEAT_SPEED), f(wheel_rate)), amble, hooves(14, 0.5, 0.7),
          "execute at %s if entity @a[tag=kd_live,distance=..%s] run return run %s" % (E["root"], f(N.NOTICE_DISTANCE), enter("notice")),
          "execute if score #wound kd matches 1.. run " + enter("notice"))
    salute = [(0, carry, "lin"), (8, pose((40, 10), (10, 95), head=(-8, 0)), "out"), (N.NOTICE_TIME - 6, pose((40, 12), (10, 96), head=(-8, 0)), "lin"), (N.NOTICE_TIME, carry, "soft")]
    state("notice", turn(6), poses("notice", salute, 1, N.NOTICE_TIME), at_t(2, sound("entity.horse.angry", 1.6, 0.8), sound("item.goat_horn.sound.2", 0.7, 1.0)),
          at_t(N.NOTICE_TIME, enter("ride")))

    # closing on you, and what he does when he is there
    near = "execute if score #off kd matches -450..450 at %s if entity %s run return run %s" % (E["root"], E["prey"][:-1] + ",distance=..%s]" % f(N.NEAR), fn("pick_near",
        "scoreboard players add #blows kd 1",
        "execute store result score #r kd run random value 1..100",
        "execute if score #r kd matches ..%d run return run %s" % (N.CHANCE_SWEEP, enter("sweep")),
        "execute if score #r kd matches ..%d run return run %s" % (N.CHANCE_SWEEP + N.CHANCE_CLEAVE, enter("cleave")), enter("rear")))
    state("ride",
          "execute at %s if entity %s run scoreboard players set #far kd 0" % (E["root"], E["prey"][:-1] + ",distance=..8]"),
          "execute at %s unless entity %s run scoreboard players set #far kd 1" % (E["root"], E["prey"][:-1] + ",distance=..8]"),
          "execute if score #far kd matches 1 run " + turn(N.RIDE_TURN), "execute if score #far kd matches 0 run " + turn(N.RIDE_TURN, -N.ASIDE),
          "execute at %s unless entity %s run %s" % (E["root"], E["prey"][:-1] + ",distance=..%s]" % f(N.TOO_NEAR), go(N.RIDE_SPEED)),
          canter, hooves(7, 0.8, 0.95),
          "execute if score #blows kd matches %d.. run return run %s" % (N.BLOWS_BEFORE_RIDING_OFF, enter("ride_off", "scoreboard players set #blows kd 0", "scoreboard players set #again kd 0")),
          "execute if score #again kd matches ..0 if score #off kd matches -500..500 at %s unless entity %s run return run %s" % (
              E["root"], E["prey"][:-1] + ",distance=..%s]" % f(N.CHARGE_FROM), enter("charge_wind", "scoreboard players set #again kd %d" % (N.CHARGE_AGAIN + N.CHARGE_WIND))),
          near,
          "execute unless score #off kd matches -1100..1100 at %s if entity %s run %s" % (E["root"], E["prey"][:-1] + ",distance=..3]", fn("behind", "scoreboard players add #blows kd 1", enter("rear"))))

    # the charge
    couched = pose((20, -48), (-8, -11), left=(5, -30), head=(8, 0))
    wind = [(0, carry, "lin"), (6, pose((35, -20), (8, 100), head=(-6, 0)), "out"), (N.CHARGE_WIND - 8, couched, "soft"), (N.CHARGE_WIND, couched, "lin")]
    state("charge_wind", at_t((1, N.CHARGE_WIND - N.CHARGE_LOCK), turn(N.CHARGE_TURN)), poses("charge_wind", wind, 1, N.CHARGE_WIND),
          at_t(1, sound("entity.horse.angry", 1.6, 1.0)), at_t(8, sound("entity.horse.breathe", 1.6, 0.7)),
          *[at_t(t, sound("entity.horse.step", 1.4, 0.6), "execute at %s run particle minecraft:block{block_state:\"minecraft:dirt\"} ^ ^0.1 ^1.2 0.3 0.05 0.3 0 12" % E["root"]) for t in (12, 17, 22)],
          at_t(N.CHARGE_WIND - N.CHARGE_LOCK, "execute at %s run tp %s ~ ~ ~" % (E["prey"], E["mark"])),
          at_t(N.CHARGE_WIND, ask(), enter("charge_run", sound("entity.horse.gallop", 1.6, 1.2))))
    lance = [on_weapon(couched, s) for s in [0.8 + 0.55 * i for i in range(20)] if s <= N.WEAPON_LENGTH - N.WEAPON_GRIP]
    lance.append(on_weapon(couched, N.WEAPON_LENGTH - N.WEAPON_GRIP))
    chest = [(0, y, z) for z in (1.35, 0.6, -0.2, -1.0) for y in (0.45, 1.3)]
    charge_hit = blow("charge", N.CHARGE_DAMAGE, HEAVY)
    fn("hurt/charge", [touch(p, N.BLADE_THICK, charge_hit) for p in lance], [touch(p, 0.42, charge_hit) for p in chest],
       [touch((x, y, z + N.CHARGE_SPEED / 2), N.BLADE_THICK, charge_hit) for x, y, z in lance[-3:]])
    run = loop("charge", [dict(couched, lift=UP + 0.06 * math.sin(2 * math.pi * i / 6)) for i in range(6)])
    running = [go(N.CHARGE_SPEED), run, hooves(3, 1.3, 1.2), "execute at %s as @a[tag=kd_live,tag=!kd_hit,distance=..9] run function %s" % (SEEN, own("hurt/charge")),
               "execute at %s run particle minecraft:block{block_state:\"minecraft:grass_block\"} ^ ^0.1 ^-1 0.4 0.05 0.4 0 6" % E["root"]]
    state("charge_run", running,
          "execute at %s positioned ^ ^ ^-60 if entity %s run return run %s" % (E["root"], E["mark"][:-1] + ",distance=..60]", fn("run_past", "scoreboard players set #state kd %d" % NUM["charge_past"], "scoreboard players set #t kd 0")),
          at_t(60, call("run_past")))
    past = max(1, round(N.CHARGE_PAST / N.CHARGE_SPEED))
    state("charge_past", running, at_t(past, enter("wheel", sound("entity.horse.breathe", 1.5, 0.8))))
    state("wheel", at_t((1, 6), go(N.CHARGE_SPEED * 0.5)), at_t((7, 999), go(N.WHEEL_SPEED), turn(N.WHEEL_TURN)),
          poses("wheel", [(0, couched, "lin"), (18, carry, "soft")], 1, 18), at_t((19, 999), amble), hooves(12, 0.6, 0.7),
          at_t(N.WHEEL_TIME, enter("ride")))
    away, back = N.RIDE_OFF_TIME, N.RIDE_OFF_TIME + N.COME_ROUND_TIME
    state("ride_off", at_t((1, away), turn(N.RIDE_OFF_TURN, 180), go(N.RIDE_OFF_SPEED)), at_t((away + 1, back), turn(N.COME_ROUND_TURN), go(N.WHEEL_SPEED)), canter, hooves(5, 1.0, 1.05),
          "execute if score #t kd matches %d.. at %s if entity %s run return run %s" % (back, E["root"], E["prey"][:-1] + ",distance=..%s]" % f(N.CHARGE_AFTER_FROM), enter("ride")),
          at_t(back, enter("charge_wind")))

    # one wind-up, two endings
    raised = pose((75, 42), (135, 32), head=(4, 14))
    raised_set = pose((78, 45), (140, 34), head=(4, 16))
    opening = [(0, carry, "lin"), (N.WIND - 5, raised, "out"), (N.WIND, raised_set, "lin")]
    follow = lambda to: at_t((1, to - N.WIND_LOCK), turn(N.WIND_TURN, -N.ASIDE))
    heard = at_t(1, sound("entity.horse.breathe", 1.2, 0.9), sound("item.armor.equip_netherite", 1.2, 0.7))
    end = N.WIND + N.SWEEP_TIME
    keys = opening + [(N.WIND + N.SWEEP_TIME * 0.35, pose((85, -5), (95, -20), head=(6, 14)), "in"), (end, pose((5, -22), (-4, -25), head=(8, -4)), "lin"),
                      (end + 4, pose((-10, 5), (-15, 25), head=(4, -6)), "out"), (end + N.SWEEP_REST, carry, "soft")]
    hit = blow("sweep", N.SWEEP_DAMAGE, LIGHT)
    state("sweep", at_t(N.WIND + 1 - N.SHIELD_ASKED, ask()), follow(N.WIND), heard, poses("sweep", keys, 1, end + N.SWEEP_REST), at_t(N.WIND + 1, sound("entity.player.attack.sweep", 1.6, 0.6)),
          *[strike("sweep", t, swept(keys, t, 4, N.WEAPON_GRIP), N.BLADE_THICK, hit) for t in range(N.WIND + 2, end + 1)], at_t(end + N.SWEEP_REST, enter("ride")))
    falls = N.WIND + N.CLEAVE_HANG
    end = falls + N.CLEAVE_TIME
    hang = pose((50, 72), (N.ASIDE + 180, 52), head=(10, 14))
    keys = opening + [(N.WIND + 6, hang, "out"), (falls, dict(hang, wpn=(N.ASIDE + 180, 49)), "lin"), (falls, dict(hang, wpn=(N.ASIDE, 131)), "lin"),
                      (end, pose((N.ASIDE, -18), (N.ASIDE, -39), head=(18, 14)), "in"), (end + 12, pose((N.ASIDE, -18), (N.ASIDE, -38), head=(18, 14)), "lin"),
                      (end + N.CLEAVE_REST, carry, "soft")]
    hit = blow("cleave", N.CLEAVE_DAMAGE, HEAVY)
    tip = on_weapon(play(keys, end), N.WEAPON_LENGTH - N.WEAPON_GRIP)
    state("cleave", at_t(falls + 1 - N.SHIELD_ASKED, ask()), follow(falls), heard, poses("cleave", keys, 1, end + N.CLEAVE_REST), at_t(falls + 1, sound("entity.player.attack.sweep", 1.8, 0.45)),
          *[strike("cleave", t, swept(keys, t, 7, N.WEAPON_GRIP), N.BLADE_THICK, hit) for t in range(falls + 1, end + 1)],
          at_t(end, sound("block.anvil.land", 0.6, 0.6), "execute at %s positioned ^%s ^ ^%s run particle minecraft:block{block_state:\"minecraft:dirt\"} ~ ~0.1 ~ 0.4 0.1 0.4 0.1 40" % (SEEN, f(tip[0]), f(tip[2]))),
          at_t(end + N.CLEAVE_REST, enter("ride")))

    # the horse rears; its hooves send a ring out
    gather, up_for = 10, N.REAR_TIME - 4
    keys = [(0, carry, "lin"), (gather, pose((32, -30), (12, 74), left=(10, -20), head=(-6, 0)), "soft"), (gather + 6, pose((40, 5), (15, 70), left=(5, -20), lift=UP + 0.45, ahead=-0.75), "out"), (up_for, pose((40, 12), (15, 74), left=(5, -20), lift=UP + 0.5, ahead=-0.8), "lin"),
            (N.REAR_TIME, pose((25, -40), (10, 70), head=(10, 0)), "in"), (N.REAR_TIME + N.RING_REST, carry, "soft")]
    low = on_the_ground("ring", blow("ring", N.RING_DAMAGE, THROUGH))
    out, r, t = [], N.RING_START, N.REAR_TIME
    centre = "execute at %s positioned ^ ^ ^1.2 rotated 0 0 run " % E["root"]
    fn("ring/reach", ring_of(N.RING_REACH, 56, REACH))
    while r < N.RING_REACH + N.RING_SPEED - 1e-6:
        r1 = min(r, N.RING_REACH)
        fn("ring/go_%d" % t, ring_of(r1, max(12, int(r1 * 9)), "minecraft:block{block_state:\"minecraft:dirt\"}", 0.25), ring_of(r1, max(12, int(r1 * 5)), "minecraft:cloud", 0.15),
           "execute as @a[tag=kd_live,tag=!kd_hit,distance=%s..%s] run %s" % (f(0 if t == N.REAR_TIME else max(0, r1 - 1.5 * N.RING_SPEED)), f(r1), low))
        out += at_t(t, centre + call("ring/go_%d" % t))
        r, t = r + N.RING_SPEED, t + 1
    state("rear", at_t(1, sound("entity.horse.breathe", 2, 0.6)), at_t(1, "damage %s 2 minecraft:generic" % E["rearer"]), at_t(gather, rear_up("rearer"), swap(True), sound("entity.horse.angry", 2, 0.7)), [at_t(k, rear_up("rearer")) for k in range(N.REAR_TIME - 24, gather, -19)], at_t(N.REAR_TIME + N.RING_REST - 2, swap(False)),
          *[at_t(k, centre + call("ring/reach")) for k in range(2, N.REAR_TIME + 1, 3)], poses("rear", keys, 1, N.REAR_TIME + N.RING_REST),
          at_t(N.REAR_TIME, sound("entity.generic.explode", 0.7, 0.7), sound("entity.horse.land", 2, 0.5)), out, at_t(N.REAR_TIME + N.RING_REST, enter("ride")))
    return carry


STAND = (0, 4, 0, -4)


def footed():
    P = lambda arm, wpn, **k: pose(arm, wpn, **{"lift": 0.0, "legs": STAND, "grip": N.FOOT_GRIP, "left": (-15, -30), **k})
    guard = P((30, -40), (-12, 28), legs=(14, 4, -14, -4))

    # thrown, down, up
    air, down = N.THROWN_TIME, N.THROWN_TIME + N.DOWN_TIME
    flail = pose((80, 60), (60, 70), left=(-80, 60), head=(-20, 0), lift=UP + 1.3, legs=(-60, 15, -20, -15))
    knee = P((25, -35), (10, 80), legs=(72, 6, 72, -6), lift=-0.72 * N.RIDER_SIZE + 0.2, head=(28, 0), left=(-20, -70))
    keys = [(0, pose((40, 12), (15, 74), lift=UP + 0.5), "lin"), (air // 2, flail, "out"), (air, dict(knee, lift=-0.7), "in"), (air + 4, knee, "out"), (down, dict(knee, head=(20, 0)), "lin"), (down + N.RISE_TIME, guard, "soft")]
    state("thrown", at_t(1, sound("entity.horse.death", 1.6, 0.8), rear_up("horse"), sound("item.armor.equip_netherite", 2, 0.5)),
          at_t((1, air), go(-N.THROWN_FAR / air)), poses("thrown", keys, 1, down + N.RISE_TIME),
          at_t(air, sound("entity.generic.big_fall", 2, 0.6), sound("block.anvil.land", 0.7, 0.8),
               "execute at %s run particle minecraft:block{block_state:\"minecraft:dirt\"} ~ ~0.1 ~ 0.8 0.1 0.8 0.1 60" % E["root"]),
          at_t(down, sound("item.armor.equip_netherite", 1.6, 0.8)), at_t(down + N.RISE_TIME, enter("walk")))

    def steps(n, swing, bounce, base):
        return [dict(base, legs=(swing * math.sin(2 * math.pi * i / n), 4, -swing * math.sin(2 * math.pi * i / n), -4), lift=bounce * abs(math.sin(2 * math.pi * i / n))) for i in range(n)]
    walking, running = loop("walk", steps(20, 26, 0.02, guard)), loop("run", steps(12, 44, 0.08, P((40, -30), (20, 15), head=(6, 0))))
    prey = lambda d: E["prey"][:-1] + ",distance=%s]" % d
    state("walk", turn(N.WALK_TURN),
          "execute at %s if entity %s run %s" % (E["root"], prey("%s.." % f(N.RUN_FROM)), go(N.RUN_SPEED)),
          "execute at %s if entity %s run %s" % (E["root"], prey("1.8..%s" % f(N.RUN_FROM)), go(N.WALK_SPEED)),
          "execute at %s if entity %s run %s" % (E["root"], prey("%s.." % f(N.RUN_FROM)), running),
          "execute at %s unless entity %s run %s" % (E["root"], prey("%s.." % f(N.RUN_FROM)), walking),
          "scoreboard players operation #c kd = #t kd", "scoreboard players set #n kd 10", "scoreboard players operation #c kd %= #n kd",
          "execute if score #c kd matches 0 run " + sound("item.armor.equip_chain", 0.8, 0.7),
          "execute if score #leapt kd matches ..0 if score #off kd matches -300..300 at %s if entity %s run return run %s" % (
              E["root"], prey("%s..%s" % (f(N.LEAP_FROM), f(N.LEAP_TO))), enter("leap", "scoreboard players set #leapt kd %d" % N.LEAP_AGAIN)),
          "execute if score #off kd matches -400..400 at %s if entity %s run %s" % (E["root"], prey("..%s" % f(N.FOOT_NEAR)), fn("pick_foot",
              "execute store result score #r kd run random value 1..100", "execute if score #r kd matches ..%d run return run %s" % (N.CHANCE_CHAIN, enter("chain")), enter("heavy"))))

    # slash, slash, and the one that waits; or only the one that waits
    lunge, back = (26, 4, -26, -4), (-20, 4, 20, -4)
    raised = P((85, 30), (140, 28), twist=30, head=(4, -25), legs=back)
    opening = [(0, guard, "lin"), (N.FOOT_WIND - 4, raised, "out"), (N.FOOT_WIND, dict(raised, twist=34.0), "lin")]
    over = P((25, 80), (185, 48), twist=12, head=(0, -8), legs=back, left=(5, 60))
    over_b = dict(over, wpn=(5, 132))
    struck = P((8, -18), (4, -24), twist=-6, head=(16, 4), legs=lunge, left=(20, -25))
    A = N.FOOT_WIND
    B = A + N.FOOT_SLASH_TIME
    C = B + N.FOOT_BETWEEN
    D = C + N.FOOT_SLASH_TIME
    H = D + N.FOOT_HANG
    X = H + N.FOOT_HEAVY_TIME
    left_end = P((-35, -8), (-85, -6), twist=-34, head=(4, 25), legs=lunge)
    right_end = P((70, -8), (95, -8), twist=30, head=(4, -20), legs=back)
    chain = opening + [(A + 1.4, P((80, -2), (85, -6), twist=20, legs=lunge), "in"), (B, left_end, "lin"), (B + 5, dict(left_end, wpn=(-105, 8), arm=(-45, 5)), "out"), (C, dict(left_end, wpn=(-115, 14), arm=(-50, 12), twist=-38.0), "lin"),
                       (C + 1.4, P((-20, -4), (-55, -6), twist=-22, legs=back), "in"), (D, right_end, "lin"), (D + 7, over, "out"), (H, dict(over, wpn=(185, 45)), "lin"), (H, dict(over_b, wpn=(5, 135)), "lin"),
                       (X, struck, "in"), (X + 10, struck, "lin"), (X + N.FOOT_REST, guard, "soft")]
    slash, heavy = blow("slash", N.FOOT_SLASH_DAMAGE, LIGHT), blow("heavy", N.FOOT_HEAVY_DAMAGE, HEAVY)
    follow = lambda a, b: at_t((a, b - N.FOOT_LOCK), turn(N.FOOT_TURN))
    hits = lambda clip, keys, a, b, n, h: [strike(clip, t, swept(keys, t, n, N.FOOT_GRIP), N.BLADE_THICK, h) for t in range(a + 1, b + 1)]
    fresh_blow = lambda t: at_t(t, "tag @a remove kd_hit")
    woosh = lambda t, p: at_t(t, sound("entity.player.attack.sweep", 1.5, p))
    thud = lambda t: at_t(t, sound("block.anvil.land", 0.5, 0.8), "execute at %s run particle minecraft:block{block_state:\"minecraft:dirt\"} ^ ^0.1 ^3.6 0.4 0.1 0.4 0.1 30" % SEEN)
    clink = at_t(1, sound("item.armor.equip_netherite", 1.3, 0.9))
    state("chain", *[at_t(k + 1 - N.SHIELD_ASKED, ask()) for k in (A, C, H)], clink, follow(1, A), follow(B + 1, C), follow(D + 1, H), at_t((A - 3, B), go(N.FOOT_STEP)), at_t((C - 3, D), go(N.FOOT_STEP)), at_t((H - 3, X), go(N.FOOT_STEP)),
          poses("chain", chain, 1, X + N.FOOT_REST), hits("chain", chain, A, B, 4, slash), fresh_blow(B + 1), hits("chain", chain, C, D, 4, slash), fresh_blow(D + 1), hits("chain", chain, H, X, 6, heavy),
          woosh(A + 1, 0.9), woosh(C + 1, 1.0), woosh(H + 1, 0.6), thud(X), at_t(X + N.FOOT_REST, enter("walk")))
    H = A + N.FOOT_HANG
    X = H + N.FOOT_HEAVY_TIME
    alone = opening + [(A + 6, over, "out"), (H, dict(over, wpn=(185, 45)), "lin"), (H, dict(over_b, wpn=(5, 135)), "lin"), (X, struck, "in"), (X + 10, struck, "lin"), (X + N.FOOT_SHORT_REST, guard, "soft")]
    state("heavy", at_t(H + 1 - N.SHIELD_ASKED, ask()), clink, follow(1, H), at_t((H - 4, X), go(N.FOOT_STEP)), poses("heavy", alone, 1, X + N.FOOT_SHORT_REST), hits("heavy", alone, H, X, 6, heavy), woosh(H + 1, 0.6), thud(X),
          at_t(X + N.FOOT_SHORT_REST, enter("walk")))

    # the leap
    J, L = N.LEAP_WIND, N.LEAP_WIND + N.LEAP_TIME
    S = L + N.SEEN_LATE   # he is seen to land this much after the marker does, and the blow falls when he is seen to
    crouch = P((60, -10), (150, 20), lift=-0.3, legs=(40, 6, -50, -6), head=(10, 0))
    keys = [(0, guard, "lin"), (J - 6, crouch, "out"), (J, dict(crouch, lift=-0.36), "lin")]
    fly = [P((20, 75), (185, 50), legs=(35, 6, 35, -6)), P((8, -10), (4, -50), legs=(35, 6, -40, -6), lift=-0.1, head=(20, 0))]
    leap_keys = keys + [(J + 4, dict(fly[0], lift=0.0), "out"), (S - 3, dict(fly[0], lift=0.0), "lin"), (S - 3, dict(fly[0], wpn=(5, 130), lift=0.0), "lin"), (S, fly[1], "in"), (S + 12, fly[1], "lin"), (S + N.LEAP_REST, guard, "soft")]

    def leaping(t):
        p = play(leap_keys, t)
        if J < t < L:
            u = (t - J) / N.LEAP_TIME
            p = dict(p, lift=4 * N.LEAP_HIGH * u * (1 - u))
        return p
    shown = []
    for t in range(1, S + N.LEAP_REST + 1):
        show("pose/leap_%d" % t, leaping(t))
        shown += at_t(t, showing("pose/leap_%d" % t))
    fn("ring/leap", ring_of(N.LEAP_REACH, 40, REACH))
    bins = [(i * 0.5, (i + 1) * 0.5) for i in range(int(2 * N.LEAP_TO) + 8)]
    measure = fn("leap_far", "scoreboard players set #step kd 0", ["execute at %s if entity %s run scoreboard players set #step kd %d" % (E["root"], E["mark"][:-1] + ",distance=%s..%s]" % (f(a), f(b)), i) for i, (a, b) in enumerate(bins)])
    step = fn("leap_step", ["execute if score #step kd matches %d run return run %s" % (i, go(max(0, (a + b) / 2 - 1.2) / N.LEAP_TIME)) for i, (a, b) in enumerate(bins)])
    leap = on_the_ground("leap", blow("leap", N.LEAP_DAMAGE, THROUGH))
    state("leap", clink, at_t((1, J - N.LEAP_LOCK), turn(N.FOOT_TURN + 3), "execute at %s run tp %s ~ ~ ~" % (E["prey"], E["mark"]), "execute at %s run tp %s ~ {{ground}} ~" % (E["mark"], E["mark"])),
          at_t(J - N.LEAP_LOCK, measure), *[at_t(t, "execute at %s rotated 0 0 run %s" % (E["mark"], call("ring/leap"))) for t in range(3, S + 1, 3)],
          at_t((J + 1, L), step), shown, at_t(J + 1, sound("entity.player.attack.sweep", 1.5, 0.5)),
          at_t(S, sound("entity.generic.explode", 0.7, 0.9), "execute at %s run %s" % (E["mark"], fn("leap_lands",
              *[ring_of(r, int(r * 10), "minecraft:block{block_state:\"minecraft:dirt\"}", 0.2) for r in (1, N.LEAP_REACH * 0.6, N.LEAP_REACH)],
              "execute as @a[tag=kd_live,tag=!kd_hit,distance=..%s] run %s" % (f(N.LEAP_REACH), leap)))),
          at_t(S + N.LEAP_REST, enter("walk")))

    # the end of him
    keys = [(0, guard, "lin"), (10, knee, "soft"), (40, dict(knee, head=(40, 0)), "lin")]
    state("dead", poses("dead", keys, 1, 40), at_t(1, sound("entity.iron_golem.death", 1.5, 0.6)), at_t(10, sound("block.anvil.land", 0.6, 0.5)),
          at_t(50, sound("entity.warden.sonic_charge", 0.5, 1.4), "execute at %s run particle minecraft:cloud ~ ~1 ~ 0.4 0.6 0.4 0.03 60" % E["root"],
               PARK % "kd_rider", PARK % "kd_flesh", "bossbar set %s:knight visible false" % NAME))
    return guard


# ---------------------------------------------------------------- the frame round it all

FLESH = [  # the bodies your blows land on: name, kind, its own width and height, size, and where on him, for the horse and for the man
    ("barrel", "pig", 2.33 * N.HORSE_SIZE / 1.3, (0, 0, 0), True),
    ("neck", "bat", 2.0 * N.HORSE_SIZE / 1.3, (0, 1.3, 1.55), True),
    ("rump", "bat", 1.8 * N.HORSE_SIZE / 1.3, (0, 0.8, -1.2), True),
    ("man", "bat", 2.6 * N.RIDER_SIZE / 1.3, (0, UP, 0), False),
]


def body(tag, kind, size):
    return ("{Tags:[\"kd\",\"kd_flesh\",\"kd_%s\"],NoAI:1b,Silent:1b,NoGravity:1b,PersistenceRequired:1b,Health:1024f,%sattributes:[{id:\"minecraft:max_health\",base:1024},{id:\"minecraft:scale\",base:%s},"
            "{id:\"minecraft:knockback_resistance\",base:1}],active_effects:[{id:\"minecraft:invisibility\",amplifier:0b,duration:-1,show_particles:0b}]}" % (tag, "BatFlags:0b," if kind == "bat" else "", f(size)))


def armour(piece, trim=True):
    t = ",\"minecraft:trim\":{pattern:\"minecraft:%s\",material:\"minecraft:gold\"}" % {"helmet": "host", "chestplate": "coast", "leggings": "ward", "boots": "ward"}[piece]
    return "{id:\"minecraft:netherite_%s\",count:1,components:{\"minecraft:attribute_modifiers\":[]%s}}" % (piece, t if trim else "")


def frame():
    marks = ["root", "beat", "aim", "mark"] + ["seen%d" % i for i in range(1, N.SEEN_LATE + 1)]
    here = "execute positioned {{pos:%s}} run " % ARENA
    lawn = lambda anchor, wide, deep: "execute positioned {{pos:%s}} run fill ~-%d ~-1 ~-%d ~%d ~-1 ~%d minecraft:grass_block" % (anchor, wide, deep, wide, deep)
    # the floors the engine lays where no piece is given are bare and edged; one row over each edge, all of it is grass
    fn("lawn", "scoreboard players set #lawn kd 1", lawn(ARENA, FIELD // 2 + 1, FIELD // 2 + 1), lawn(CAMPED, CAMP // 2 + NOOK + 3, CAMP // 2 + 2))
    fn("make",
       "kill @e[tag=kd,type=!minecraft:player]",
       [here + "summon minecraft:marker ~ ~ ~ {Tags:[\"kd\",\"kd_%s\"]}" % m for m in marks],
       [here + "summon minecraft:horse ~ ~ ~ {Tags:[\"kd\",\"kd_%s\"],NoAI:1b,Silent:1b,Tame:1b,PersistenceRequired:1b,Variant:4,Health:1024f,attributes:[{id:\"minecraft:max_health\",base:1024},{id:\"minecraft:scale\",base:%s},{id:\"minecraft:knockback_resistance\",base:1}],"
              "equipment:{body:{id:\"minecraft:netherite_horse_armor\",count:1,components:{\"minecraft:attribute_modifiers\":[]}},saddle:{id:\"minecraft:saddle\",count:1}}}" % (h, f(N.HORSE_SIZE)) for h in ("horse", "rearer")],
       here + "summon minecraft:armor_stand ~ ~ ~ {Tags:[\"kd\",\"kd_rider\"],Marker:1b,NoGravity:1b,NoBasePlate:1b,ShowArms:1b,Silent:1b,Invulnerable:1b,DisabledSlots:4144959,attributes:[{id:\"minecraft:scale\",base:%s}],"
              "equipment:{head:%s,chest:%s,legs:%s,feet:%s}}" % (
                  f(N.RIDER_SIZE), armour("helmet"), armour("chestplate"), armour("leggings"), armour("boots")),
       here + "summon minecraft:item_display ~ ~ ~ {Tags:[\"kd\",\"kd_weapon\"],item:{id:\"minecraft:netherite_spear\",count:1},item_display:\"none\",teleport_duration:3,view_range:3f,brightness:{sky:15,block:0}}",
       "ride %s mount %s" % (E["weapon"], E["rider"]),
       [here + "summon minecraft:%s ~ ~ ~ %s" % (kind, body(tag, kind, size)) for tag, kind, size, _, _ in FLESH])
    fn("fresh",
       "scoreboard objectives add kd dummy", "scoreboard objectives add kd_wound dummy", "scoreboard objectives add kd_high dummy", "scoreboard objectives add kd_guard dummy", "scoreboard objectives add kd_slot dummy", "scoreboard objectives add kd_ask dummy",
       "scoreboard players set #3600 kd 3600",
       "scoreboard players add #fresh kd 1", "execute unless score #lawn kd matches 1 run " + call("lawn"),
       "execute store result score #n kd if entity @e[tag=kd,type=!minecraft:player]", "execute unless score #n kd matches %d run %s" % (len(marks) + 4 + len(FLESH), call("make")),
       swap(False),
       "execute positioned {{pos:%s}} run tp %s ~ ~ ~%s 0 0" % (CAMPED, E["beat"], f(N.BEAT_FROM_FIRE)),
       "execute at %s run tp %s ~%s ~ ~ 0 0" % (E["beat"], E["root"], f(N.BEAT_RADIUS)),
       ["tp %s %s" % ("@e[type=minecraft:marker,tag=kd_seen%d" % i + ONE, E["root"]) for i in range(1, N.SEEN_LATE + 1)],
       "tag @a remove kd_hit", "tag @a remove kd_prey", "tag @a remove kd_live", "scoreboard players set @a kd_wound 0",
       ["scoreboard players set #%s kd 0" % s for s in ("state", "t", "blows", "again", "leapt", "lost", "fell", "thrown", "loose", "wound", "off", "far")],
       "scoreboard players set #hp kd %d" % (N.HEALTH * 10),
       "bossbar add %s:knight \"The Mounted Knight\"" % NAME, "bossbar set %s:knight max %d" % (NAME, N.HEALTH * 10), "bossbar set %s:knight value %d" % (NAME, N.HEALTH * 10),
       "bossbar set %s:knight color red" % NAME, "bossbar set %s:knight visible false" % NAME,
       call("place"),
       "schedule function %s 1t" % own("tick"))

    fn("tick",
       "schedule function %s 1t" % own("tick"),
       "execute unless entity %s run return 0" % E["root"],
       "scoreboard players add #tick kd 1",
       "scoreboard players set @a kd_wound 0", "scoreboard players add @a kd_high 0", "scoreboard players add @a kd_guard 0",
       # who is in the fight
       "tag @a remove kd_live",
       "execute at %s run tag @a[gamemode=adventure,distance=..%s] add kd_live" % (E["beat"], f(N.LEASH)),
       "execute positioned {{pos:%s}} run tag @a[distance=..%s] remove kd_live" % (CAMPED, f(N.SAFE_BY_FIRE)),
       "execute as @a[tag=kd_live] if data entity @s {Health:0.0f} run scoreboard players set #fell kd 1",
       "execute as @a[tag=kd_live] if data entity @s {Health:0.0f} run tag @s remove kd_live", "execute if entity @a[tag=kd_live] run scoreboard players set #fell kd 0",
       "execute as @a[tag=kd_live] store result score @s kd_high run data get entity @s Pos[1] 100",
       "scoreboard players remove @a[tag=kd_live] kd_high {{ground100}}",
       "execute if entity @a[tag=kd_live] run scoreboard players set #lost kd 0", "execute unless entity @a[tag=kd_live] run scoreboard players add #lost kd 1",
       "execute if score #state kd matches 1..%d if score #lost kd matches %d.. run return run %s" % (NUM["dead"] - 1, N.FORGET_TIME, call("fresh")),
       "execute if score #state kd matches 1..%d if score #fell kd matches 1 if score #lost kd matches %d.. run return run %s" % (NUM["dead"] - 1, N.FALLEN_TIME, call("fresh")),
       "tag @a[tag=kd_prey,tag=!kd_live] remove kd_prey",
       "execute if score #state kd matches %d run tag @a remove kd_prey" % NUM["ride"], "execute if score #state kd matches %d run tag @a remove kd_prey" % NUM["walk"],
       "execute unless entity @a[tag=kd_prey] at %s run tag @a[tag=kd_live,limit=1,sort=nearest] add kd_prey" % E["root"],
       "execute if score #state kd matches 0..%d run %s" % (NUM["dead"] - 1, call("wounds")),
       "scoreboard players remove #again kd 1", "scoreboard players remove #leapt kd 1", "scoreboard players add #t kd 1",
       call("act"),
       call("place"),
       "bossbar set %s:knight players @a[tag=kd_live]" % NAME)

    # what your blows did: the worst any one of his bodies took this tick
    fn("wounds",
       "execute as %s store result score @s kd run data get entity @s Health 10" % E["flesh"],
       "scoreboard players set #least kd 10240", "scoreboard players operation #least kd < %s kd" % E["flesh"],
       "scoreboard players set #wound kd 10240", "scoreboard players operation #wound kd -= #least kd",
       "execute if score #wound kd matches 1.. run " + fn("wounded",
           "execute as %s run data modify entity @s Health set value 1024f" % E["flesh"],
           "execute if score #state kd matches 0 unless entity @a[tag=kd_live] run return 0",
           "scoreboard players operation #hp kd -= #wound kd",
           "execute if score #thrown kd matches 0 if score #hp kd matches ..%d run scoreboard players set #hp kd %d" % (N.UNHORSED_AT * 10 - 1, N.UNHORSED_AT * 10),
           "execute store result bossbar %s:knight value run scoreboard players get #hp kd" % NAME,
           sound("entity.iron_golem.hurt", 0.9, 1.5), sound("block.anvil.hit", 0.25, 1.6),
           "execute at %s run particle minecraft:crit ~ ~%s ~ 0.4 0.6 0.4 0.4 14" % (E["rider"], f(1.2 * N.RIDER_SIZE)),
           "execute if score #thrown kd matches 0 if score #hp kd matches ..%d run return run %s" % (N.UNHORSED_AT * 10, fn("unhorse",
               "scoreboard players set #thrown kd 1", "scoreboard players add #thrown_ever kd 1", "scoreboard players set #loose kd 1",
               *swap(False), PARK % "kd_rearer", *[PARK % ("kd_" + tag) for tag, _, _, _, horse in FLESH if horse], enter("thrown"))),
           "execute if score #hp kd matches ..0 run " + enter("dead", "bossbar set %s:knight value 0" % NAME,
               "tellraw @a {\"text\":\"The knight is down. Rest at the fire and he rides again.\",\"color\":\"gold\"}")))

    fn("act", ["execute if score #state kd matches %d run return run %s" % (NUM[s], call("do/" + s)) for s in STATES])

    fn("place",
       "execute if score #state kd matches 1..%d run bossbar set %s:knight visible true" % (NUM["dead"] - 1, NAME),
       "execute if score #thrown kd matches 0 at %s run tp %s ~ ~ ~ ~ 0" % (E["root"], E["horse"]),
       "execute if score #thrown kd matches 0 at %s run tp %s ~ ~ ~ ~ 0" % (E["root"], E["rearer"]),
       ["execute if score #thrown kd matches 0 run data modify entity %s Health set value 1024f" % E[h] for h in ("horse", "rearer")],
       "execute if score #loose kd matches 1.. run " + fn("horse_loose",
           "scoreboard players add #loose kd 1",
           "execute if score #loose kd matches 18..30 as %s at @s run tp @s ^ ^ ^0.35 ~11 0" % E["horse"], "execute if score #loose kd matches 31..95 as %s at @s run tp @s ^ ^ ^0.6" % E["horse"],
           "execute if score #loose kd matches 18..95 run data modify entity %s Motion set value [0.0d,0.0d,0.0d]" % E["horse"],
           ["execute if score #loose kd matches %d at %s run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1" % (k, E["horse"]) for k in range(20, 95, 5)],
           "execute if score #loose kd matches 96.. at %s run particle minecraft:poof ~ ~1 ~ 0.6 0.6 0.6 0.02 30" % E["horse"],
           "execute if score #loose kd matches 96.. run " + PARK % "kd_horse", "execute if score #loose kd matches 96.. run scoreboard players set #loose kd 0"),
       ["execute %sat %s run tp @e[tag=kd_%s,type=!minecraft:player%s ^%s ^%s ^%s ~ 0" % ("" if horse else "if score #thrown kd matches 0 ", E["root"], tag, ONE, *map(f, off)) for tag, _, _, off, horse in FLESH],
       "execute if score #thrown kd matches 1 at %s run tp @e[tag=kd_man,type=!minecraft:player%s ~ ~ ~ ~ 0" % (E["rider"], ONE),
       ["tp %s %s" % ("@e[type=minecraft:marker,tag=kd_seen%d" % i + ONE, "@e[type=minecraft:marker,tag=kd_seen%d" % (i - 1) + ONE if i > 1 else E["root"]) for i in range(N.SEEN_LATE, 0, -1)])


def write(ground):
    mounted()
    footed()
    frame()
    shutil.rmtree(os.path.join(ROOT, "content"), ignore_errors=True)
    shields()
    for name, lines in FILES.items():
        path = os.path.join(OUT, name + ".mcfunction")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as h:
            h.write("\n".join(lines).replace("{{ground100}}", str(ground * 100)).replace("{{ground}}", str(ground)) + "\n")
    return len(FILES), sum(map(len, FILES.values()))
