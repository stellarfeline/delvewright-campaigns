"""The knight: every function of him, written from the numbers.

One marker, `kd_root`, is where he is and which way he faces; everything drawn is put to it each tick. A move is a clip: poses at ticks, how he
turns and goes meanwhile, and the ticks at which the weapon hurts. The weapon hurts at points taken along the very shaft that is drawn, between one
tick's pose and the next, and against the place his body is drawn at, which is `SEEN_LATE` ticks behind the marker."""
import json
import math
import os
import shutil

import fk
import hits
import knight_numbers as N
from hits import FIST, HEAVY, LIGHT, UNDER
from documents import ARENA, CAMP, CAMPED, FIELD, NAME, NOOK, ROOT

WORDS = {"name": "The Mounted Knight", "down": "The knight is down. Rest at the fire and he rides again."}   # what a player reads of him

OUT = os.path.join(ROOT, "beyond", "function", "knight")
FILES = {}
ONE = ",limit=1,sort=arbitrary]"
E = {"root": "@e[type=minecraft:marker,tag=kd_root" + ONE, "beat": "@e[type=minecraft:marker,tag=kd_beat" + ONE, "aim": "@e[type=minecraft:marker,tag=kd_aim" + ONE,
     "mark": "@e[type=minecraft:marker,tag=kd_mark" + ONE, "rider": "@e[type=minecraft:armor_stand,tag=kd_rider" + ONE, "horse": "@e[type=minecraft:horse,tag=kd_horse" + ONE, "rearer": "@e[type=minecraft:horse,tag=kd_rearer" + ONE,
     "weapon": "@e[type=minecraft:item_display,tag=kd_weapon" + ONE, "flesh": "@e[tag=kd_flesh,type=!minecraft:player]", "live": "@a[tag=kd_live]", "prey": "@a[tag=kd_prey,limit=1]", "ghosts": "@e[tag=kd_ghost,type=!minecraft:player]"}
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


def blow(name, kind, damage, source=None, **more):
    return hits.blow(fn, call, f, name, damage, kind, source or "at " + SEEN, **more)


def on_the_ground(name, then):
    """`then` for a player whose feet are no higher than `RING_JUMP`."""
    return fn("low/" + name, "scoreboard players add @s kd_high 0", "execute if score @s kd_high matches ..%d run %s" % (round(N.RING_JUMP * 100), then))


def strike(clip, t, points, half, hurts):
    """At tick `t` of a clip every player still untouched by this blow is held against the points."""
    name = "hurt/%s_%d" % (clip, t)
    fn(name, [touch(p, half, hurts) for p in points])
    return at_t(t, "execute at %s as @a[tag=kd_live,tag=!kd_hit,distance=..9] run function %s" % (SEEN, own(name)))


def swept(keys, t, steps, grip, start=N.BLADE_FROM, end=None):
    """Points along the hurting part of the weapon, from `start` past his hand to `end` or its point, at `steps` moments between tick t-1 and tick t."""
    reach = N.WEAPON_LENGTH - grip if end is None else end
    n = max(2, math.ceil(abs(reach - start) / 0.55) + 1)
    out = []
    for i in range(steps):
        p = play(keys, t - 1 + (i + 1) / steps)
        out += [on_weapon(p, start + (reach - start) * j / (n - 1)) for j in range(n)]
    return [p for p in out if -0.4 < p[1] < 2.6]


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
           "execute if score #off kd matches %d..%d rotated as %s run return run rotate %s ~ 0" % (round(-rate * 10), round(rate * 10), E["aim"], r),
           "execute if score #off kd matches 1.. rotated as %s run return run rotate %s ~%s 0" % (r, r, f(rate)),
           "execute rotated as %s run rotate %s ~-%s 0" % (r, r, f(rate)))
    return call(name)


def go(speed):
    return "execute as %s at @s run tp @s ^ ^ ^%s" % (E["root"], f(speed))


def ring_of(r, n, what, y=0.1):
    return ["particle %s ~%s ~%s ~%s 0 0 0 0 1 force" % (what, f(r * math.cos(2 * math.pi * i / n)), f(y), f(r * math.sin(2 * math.pi * i / n))) for i in range(n)]


REACH = "minecraft:dust{color:[1.0,0.35,0.1],scale:1.6}"

# ---------------------------------------------------------------- states

BALANCE = getattr(N, "BALANCE", 0)     # without this number nothing of his balance is written
STATES = ["patrol", "notice", "ride", "charge_wind", "charge_run", "charge_past", "wheel", "sweep", "cleave", "rear", "ride_off", "kick", "back",
          "cut", "backcut", "butt", "shoulder", "thrown", "walk", "chain", "heavy", "leap", "foot_cut", "foot_backcut", "whirl", "bash", *(["reel", "foot_reel"] if BALANCE else []), "dead"]
NUM = {s: i for i, s in enumerate(STATES)}


def enter(state, *more):
    name = "go/" + state
    if name not in FILES:
        fn(name, "scoreboard players set #state kd %d" % NUM[state], "scoreboard players set #t kd 0", "tag @a remove kd_hit", "scoreboard players set #reared kd 0" if state != "ride" else [], *more)
    return call(name)


def state(name, *lines):
    fn("do/" + name, *lines)


def poses(clip, keys, first, last):
    out = []
    for t in range(first, last + 1):
        show("pose/%s_%d" % (clip, t), play(keys, t))
        out += at_t(t, showing("pose/%s_%d" % (clip, t)))
    return out


def begun(clip, starts, keys, upto, last):
    """A clip that may begin from several poses: `starts` by what #from says, until tick `upto`; `keys` are the rest of it."""
    out = []
    for i, start in starts.items():
        for t in range(1, upto + 1):
            show("pose/%s_from%d_%d" % (clip, i, t), play([(0, start, "lin")] + keys, t))
            out.append("execute if score #from kd matches %d if score #t kd matches %d run %s" % (i, t, showing("pose/%s_from%d_%d" % (clip, i, t))))
    return out + poses(clip, keys, upto + 1, last)


def loop(name, frames):
    """A standing pose that moves a little: shown by #t, round and round."""
    n = len(frames)
    lines = ["scoreboard players operation #c kd = #t kd", "scoreboard players set #n kd %d" % n, "scoreboard players operation #c kd %= #n kd"]
    for i, p in enumerate(frames):
        show("pose/%s_%d" % (name, i), p)
        lines.append("execute if score #c kd matches %d run return run %s" % (i, showing("pose/%s_%d" % (name, i))))
    return fn("loop/" + name, lines)


def bearing():
    """Where the prey stands off his nose, in tenths of a degree, right of it above zero: #side."""
    if "bearing" not in FILES:
        r = E["root"]
        fn("bearing", "execute at %s facing entity %s feet run tp %s ~ ~ ~ ~ 0" % (r, E["prey"], E["aim"]), "execute store result score #side kd run data get entity %s Rotation[0] 10" % E["aim"],
           "execute store result score #yaw kd run data get entity %s Rotation[0] 10" % r, "scoreboard players operation #side kd -= #yaw kd", "scoreboard players add #side kd 5400",
           "scoreboard players operation #side kd %= #3600 kd", "scoreboard players remove #side kd 1800")
    return call("bearing")


def chosen(name, weights, what):
    """One of `what`, by its weight in `weights`."""
    lines, upto = ["execute store result score #r kd run random value 1..%d" % sum(weights.values())], 0
    for key, w in weights.items():
        upto += w
        lines.append("execute if score #r kd matches ..%d run return run %s" % (upto, what[key]))
    return fn(name, lines)


def prey_within(d):
    return E["prey"][:-1] + ",distance=..%s]" % f(d)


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


LANES = [(s * (k + 1) * N.GHOST_APART, (k + 1) * N.GHOST_BEHIND) for k in range(N.GHOSTS) for s in (1, -1)]   # left of him, and behind him
GHOST = [{k: "@e[tag=kd_ghost_%s_%d,type=!minecraft:player%s" % (k, i, ONE) for k in ("horse", "rider", "weapon")} for i in range(len(LANES))]


def ghosts_part():
    """The phantoms: they stand where he does, unseen; they are given their shapes, and go out to either side; in the run they hold their places."""
    def put(name, share):
        return fn(name, ["execute at %s run tp %s ^%s ^ ^%s ~ 0" % (E["root"], g["horse"], f(x * share), f(-z * share)) for g, (x, z) in zip(GHOST, LANES)],
                  ["execute at %s run tp %s ^ ^%s ^ ~ 0" % (g["horse"], g["rider"], f(UP)) for g in GHOST],
                  ["rotate %s ~ 0" % g["weapon"] for g in GHOST] and ["execute rotated as %s run rotate %s ~ 0" % (g["rider"], g["weapon"]) for g in GHOST],
                  ["data modify entity %s EatingHaystack set value 0b" % g["horse"] for g in GHOST],
                  ["data modify entity %s Pose set from entity %s Pose" % (g["rider"], E["rider"]) for g in GHOST],
                  ["data modify entity %s transformation set from entity %s transformation" % (g["weapon"], E["weapon"]) for g in GHOST])
    put("ghost/home", 0), put("ghost/ride", 1)
    gold = lambda piece: "minecraft:golden_%s" % piece
    fn("ghost/seen", ["item replace entity %s armor.body with %s" % (g["horse"], gold("horse_armor")) for g in GHOST],
       ["item replace entity %s armor.%s with %s" % (g["rider"], slot, gold(piece)) for g in GHOST for slot, piece in (("head", "helmet"), ("chest", "chestplate"), ("legs", "leggings"), ("feet", "boots"))],
       ["item replace entity %s contents with %s" % (g["weapon"], gold("spear")) for g in GHOST],
       sound("entity.illusioner.prepare_mirror", 1.6, 0.8), ["execute at %s run particle minecraft:end_rod ~ ~1.4 ~ 0.5 0.8 0.5 0.03 12" % g["horse"] for g in GHOST])
    fn("ghost/gone", ["execute at %s run particle minecraft:end_rod ~ ~1.4 ~ 0.6 0.8 0.6 0.05 16" % g["horse"] for g in GHOST],
       ["item replace entity %s armor.body with minecraft:air" % g["horse"] for g in GHOST],
       ["item replace entity %s armor.%s with minecraft:air" % (g["rider"], slot) for g in GHOST for slot in ("head", "chest", "legs", "feet")],
       ["item replace entity %s contents with minecraft:air" % g["weapon"] for g in GHOST], "scoreboard players set #ghosts kd 3")
    steps = [at_t(t, put("ghost/part_%d" % (t - N.GHOST_AT), min(1, EASE["soft"](min(1, (t - N.GHOST_AT) / N.GHOST_PART_TIME))))) for t in range(N.GHOST_AT, N.GHOST_AT + N.GHOST_PART_TIME + 1)]
    return [at_t((1, N.GHOST_AT - 1), call("ghost/home")), at_t(N.GHOST_AT, call("ghost/seen")), steps, at_t((N.GHOST_AT + N.GHOST_PART_TIME + 1, 999), call("ghost/ride"))]


# ---------------------------------------------------------------- light blows

def linked(t, left_at, near=N.CHAIN_NEAR, then="light/next"):
    """At tick `t` of a light blow: the next of its chain, if there is one and you are still near; `left_at` says from which pose it will begin."""
    return at_t(t, "scoreboard players set #from kd %d" % left_at, "execute if score #more kd matches 1.. at %s if entity %s run return run %s" % (E["root"], prey_within(near), call(then)))


def held_back(wind):
    """Some light blows wait a moment at the top of their wind-up."""
    return "execute if score #t kd matches %d if score #wait kd matches 1.. run %s" % (wind - 1, fn("light/wait_%d" % wind, "scoreboard players remove #wait kd 1", "scoreboard players set #t kd %d" % (wind - 2)))


def rests(end, one, chain, to):
    return ["execute if score #links kd matches 0 if score #t kd matches %d run return run %s" % (end + one, enter(to)), at_t(end + chain, enter(to)),
            "execute if score #links kd matches 1.. if score #t kd matches %d run %s" % (end + 3, sound("entity.horse.breathe" if to == "ride" else "item.armor.equip_netherite", 1.3, 0.6))]


def begin_chain():
    upto, rows = 0, []
    for n, w in N.CHAIN.items():
        upto += w
        rows.append("execute if score #r kd matches ..%d run return run scoreboard players set #more kd %d" % (upto, n - 1))
    fn("light/long", "execute store result score #r kd run random value 1..%d" % upto, rows)
    fn("light/begin", "scoreboard players set #links kd 0", "scoreboard players set #ending kd 0", call("light/long"),
       "execute store result score #r kd run random value 1..100", "execute if score #more kd matches 1.. if score #r kd matches ..%d run scoreboard players set #ending kd 1" % N.CHAIN_ENDS_HEAVY)
    fn("light/hold", "scoreboard players set #wait kd 0", "execute store result score #r kd run random value 1..100", "execute if score #r kd matches ..%d run scoreboard players set #wait kd %d" % (N.CHAIN_HOLDS, N.CHAIN_HOLD))


def next_of_chain(name, heavy, mix, cut, sectors):
    """What follows in a chain. `sectors` are (from, to, what) in tenths of a degree off his nose; the last needs no bounds."""
    fn(name, "scoreboard players remove #more kd 1", "scoreboard players add #links kd 1", bearing(),
       "execute if score #more kd matches 0 if score #ending kd matches 1 if score #side kd matches -700..700 run return run " + heavy,
       chosen(name + "_mix", mix, {"cut": cut, "other": fn(name + "_side", ["execute if score #side kd matches %d..%d run return run %s" % x for x in sectors[:-1]], sectors[-1])}))


QUICK = 0.25   # a light blow hurts from this near his hand on


def lights(carry):
    """From the saddle: a cut and its return, the butt, the horse's shoulder. Gives back the poses a cut and its return end in."""
    begin_chain()
    P = lambda arm, wpn, grip=N.CUT_GRIP, **k: pose(arm, wpn, grip=grip, **k)
    fore_end, aft_end = P((-25, -25), (-75, -40), head=(12, -25)), P((70, -25), (85, -40), head=(12, 20))
    starts = {0: carry, 1: fore_end, 2: aft_end}
    spent = P((25, -50), (14, 30), head=(24, 0))
    W, X = N.CUT_WIND, N.CUT_WIND + N.CUT_TIME
    which = ["scoreboard players set #low kd 0", "execute at %s if entity %s run scoreboard players set #low kd 1" % (E["root"], prey_within(N.CUT_LOW))]
    quickly = lambda p: [sound("item.armor.equip_chain", 1.6, p), sound("entity.horse.breathe", 1.0, 1.7)]
    for name, offset, left_at, clips in (
            ("cut", -N.ASIDE, 1, {1: [P((100, 5), (150, -25), head=(10, 25)), P((75, -25), (100, -56), head=(12, 15)), P((15, -12), (15, -30), head=(12, 0)), dict(fore_end, wpn=(-95, -54))],
                                  0: [P((100, 10), (145, -8), head=(8, 25)), P((75, -20), (85, -34), head=(10, 15)), P((15, -12), (5, -24), head=(10, 0)), dict(fore_end, wpn=(-80, -34))]}),
            ("backcut", 0, 2, {1: [P((-40, 0), (-145, -25), head=(10, -28)), P((-35, -20), (-100, -56), head=(12, -18)), P((5, -12), (-10, -30), head=(12, 0)), dict(aft_end, wpn=(105, -54))],
                               0: [P((-40, 5), (-140, -8), head=(8, -28)), P((-35, -15), (-85, -34), head=(10, -18)), P((5, -12), (0, -24), head=(10, 0)), dict(aft_end, wpn=(85, -34))]})):
        enter(name, which, call("light/hold"))
        hit = blow(name, LIGHT, N.CUT_DAMAGE, quick=True)
        for low, (up, side, front, far) in clips.items():
            clip = "%s_%s" % (name, "low" if low else "flat")
            keys = [(W - 3, up, "out"), (W, up, "lin"), (W + N.CUT_TIME * 0.34, side, "lin"), (W + N.CUT_TIME * 0.67, front, "lin"), (X, far, "lin"), (X + 3, far, "lin"), (X + N.LIGHT_REST, spent, "soft"), (X + N.CHAIN_REST - 4, spent, "lin"), (X + N.CHAIN_REST, carry, "soft")]
            fn("do/" + clip, begun(clip, starts, keys, W, X + N.CHAIN_REST), *[strike(clip, t, swept(keys, t, 6, N.CUT_GRIP, QUICK), N.BLADE_THICK, hit) for t in range(W + 1, X + 1)])
        state(name, held_back(W), at_t((1, W - N.CUT_LOCK), turn(N.CUT_TURN, offset)), at_t(1, quickly(1.7)), at_t(W + 1, sound("entity.player.attack.sweep", 1.4, 1.35)),
              ["execute if score #low kd matches %d run %s" % (low, call("do/%s_%s" % (name, "low" if low else "flat"))) for low in (1, 0)], linked(X + 1, left_at), rests(X, N.LIGHT_REST, N.CHAIN_REST, "ride"))
    fn("light/cut", "execute if score #from kd matches 1 run return run " + enter("backcut"), "execute if score #from kd matches 2 run return run " + enter("cut"),
       "execute if score #side kd matches ..-200 run return run " + enter("backcut"), enter("cut"))

    # the butt: the lance is laid level across him, point to the left, and its other end goes down and back along his right side
    W, X, grip = N.BUTT_WIND, N.BUTT_WIND + N.BUTT_TIME, 2.9
    B = lambda arm, toward, down, **k: pose(arm, (toward - 180, down), grip=grip, **k)
    across, back = B((60, 0), 35, 12, head=(10, 30)), B((110, -35), 172, 48, head=(14, 50))
    keys = [(W - 3, across, "out"), (W, across, "lin"), (W + 1, B((80, -25), 62, 50, head=(14, 36)), "lin"), (X, back, "lin"), (X + 3, back, "lin"), (X + N.LIGHT_REST, spent, "soft"), (X + N.CHAIN_REST - 4, spent, "lin"), (X + N.CHAIN_REST, carry, "soft")]
    hit = blow("butt", LIGHT, N.BUTT_DAMAGE, quick=True)
    enter("butt", call("light/hold"))
    state("butt", held_back(W), at_t((1, W - N.CUT_LOCK), turn(N.CUT_TURN, -105)), at_t(1, sound("item.armor.equip_chain", 1.6, 1.2), sound("item.shield.block", 0.7, 1.7)), begun("butt", starts, keys, W, X + N.CHAIN_REST),
          at_t(W + 1, sound("entity.player.attack.strong", 1.6, 1.0)), *[strike("butt", t, swept(keys, t, 6, grip, -0.5, -grip), N.BLADE_THICK, hit) for t in range(W + 1, X + 1)],
          linked(X + 1, 2), rests(X, N.LIGHT_REST, N.CHAIN_REST, "ride"))
    fn("light/butt", enter("butt"))

    # the horse's shoulder: it steps away from you, and is thrown back into you with its whole side
    W, X = N.SHOULDER_WIND, N.SHOULDER_WIND + N.SHOULDER_TIME
    enter("shoulder", "scoreboard players set #low kd 0", "execute if score #side kd matches 0.. run scoreboard players set #low kd 1", call("light/hold"))
    aside = lambda x: "execute as %s at @s run tp @s ^%s ^ ^" % (E["root"], f(x))
    for right, way in ((1, -1), (0, 1)):   # ^ counts to the left
        clip = "shoulder_" + "lr"[right]
        look = pose((20, -35), (-way * 6, 96), head=(16, -way * 55))
        thrown = pose((20, -45), (-way * 18, 72), head=(20, -way * 55), lift=UP + 0.08)
        keys = [(W - 3, look, "out"), (W, look, "lin"), (X, thrown, "out"), (X + 3, thrown, "lin"), (X + N.LIGHT_REST, spent, "soft"), (X + N.CHAIN_REST - 4, spent, "lin"), (X + N.CHAIN_REST, carry, "soft")]
        hit = blow(clip, LIGHT, N.SHOULDER_DAMAGE, quick=True)
        points = [(way * x, y, z) for z in (-1.4, -0.85, -0.3, 0.25, 0.8, 1.35, 1.9) for x in (0.8, 1.3) for y in (0.5, 1.3)]
        fn("do/" + clip, at_t((1, W - N.CUT_LOCK), turn(N.CUT_TURN, 90 * way)), at_t((2, W), aside(-way * N.SHOULDER_AWAY)), at_t((W + 1, X), aside(way * N.SHOULDER_SPEED)), begun(clip, starts, keys, W, X + N.CHAIN_REST),
           *[at_t(t, "execute at %s run particle minecraft:block{block_state:\"minecraft:dirt\"} ^%s ^0.1 ^ 0.15 0.05 0.9 0 16" % (SEEN, f(-way * 0.7))) for t in (2, 5, W + 1)],
           *[strike(clip, t, points, 0.4, hit) for t in range(W + 1, X + 2)])
    state("shoulder", held_back(W), at_t(1, sound("entity.horse.angry", 1.4, 1.6)), at_t(W + 1, sound("entity.horse.land", 1.8, 0.9), sound("entity.player.attack.knockback", 1.2, 0.8)),
          ["execute if score #low kd matches %d run %s" % (right, call("do/shoulder_" + "lr"[right])) for right in (1, 0)], linked(X + 2, 0), rests(X, N.LIGHT_REST, N.CHAIN_REST, "ride"))
    fn("light/shoulder", enter("shoulder"))
    fn("light/kick", "scoreboard players set #wait kd 0", enter("kick"))
    b = N.BEHIND_FROM * 10
    next_of_chain("light/next", enter("cleave"), N.MIX_LINK, call("light/cut"), [(0, b, chosen("light/beside", {"butt": 1, "shoulder": 1}, {"butt": enter("butt"), "shoulder": enter("shoulder")})), (-b, 0, enter("shoulder")), call("light/kick")])
    return fore_end, aft_end


def foot_lights(P, guard):
    """On foot: a cut and its return, a spin that reaches every side, the shoulder."""
    lunge, back = (26, 4, -26, -4), (-20, 4, 20, -4)
    L = lambda arm, wpn, **k: P(arm, wpn, **{"grip": N.FOOT_CUT_GRIP, **k})
    fore_end, aft_end = L((-35, -18), (-85, -14), twist=-34, head=(6, 22), legs=lunge), L((70, -18), (95, -14), twist=30, head=(6, -20), legs=back)
    starts = {0: guard, 1: fore_end, 2: aft_end}
    spent = P((20, -45), (8, -12), head=(24, 0), legs=(18, 4, -18, -4), lift=-0.05)
    one, chain = N.FOOT_LIGHT_REST, N.FOOT_CHAIN_REST
    after = lambda X, end: [(X, end, "lin"), (X + 3, end, "lin"), (X + one, spent, "soft"), (X + chain - 4, spent, "lin"), (X + chain, guard, "soft")]
    W, X = N.FOOT_CUT_WIND, N.FOOT_CUT_WIND + N.FOOT_CUT_TIME
    for name, left_at, up, middle, end in (("foot_cut", 1, L((95, -10), (140, 4), twist=38, head=(6, -30), legs=back), L((40, -14), (30, -12), twist=5, head=(6, 0), legs=lunge), fore_end),
                                           ("foot_backcut", 2, L((-45, -8), (-125, 4), twist=-42, head=(6, 30), legs=lunge), L((0, -14), (-20, -12), twist=-5, head=(6, 0), legs=back), aft_end)):
        keys = [(W - 3, up, "out"), (W, up, "lin"), ((W + X) / 2, middle, "lin")] + after(X, end)
        hit = blow(name, LIGHT, N.FOOT_CUT_DAMAGE, quick=True)
        enter(name, call("light/hold"))
        state(name, held_back(W), at_t((1, W - N.CUT_LOCK), turn(N.FOOT_CUT_TURN)), at_t((W - 2, X), "execute at %s unless entity %s run %s" % (E["root"], prey_within(1.3), go(N.FOOT_CUT_STEP))),
              at_t(1, sound("item.armor.equip_chain", 1.5, 1.7)), at_t(W + 1, sound("entity.player.attack.sweep", 1.3, 1.4)), begun(name, starts, keys, W, X + chain),
              *[strike(name, t, swept(keys, t, 6, N.FOOT_CUT_GRIP, QUICK), N.BLADE_THICK, hit) for t in range(W + 1, X + 1)], linked(X + 1, left_at, then="light/foot_next"), rests(X, one, chain, "walk"))
    fn("light/foot_cut", "execute if score #from kd matches 1 run return run " + enter("foot_backcut"), "execute if score #from kd matches 2 run return run " + enter("foot_cut"),
       "execute if score #side kd matches ..-300 run return run " + enter("foot_backcut"), enter("foot_cut"))

    W, X = N.WHIRL_WIND, N.WHIRL_WIND + N.WHIRL_TIME   # his whole turning is drawn a moment late, so the blade hurts a tick after the pose
    coil = L((60, -25), (80, -8), twist=60, head=(14, -40), legs=(40, 8, -30, -8), lift=-0.28)
    spun = dict(coil, twist=-300, lift=-0.05, head=(6, 0), legs=lunge)
    keys = [(W - 3, coil, "out"), (W, coil, "lin"), (X, spun, "lin"), (X, dict(spun, twist=60), "lin"), (X + 3, dict(spun, twist=45), "lin"), (X + one, spent, "soft"), (X + chain - 4, spent, "lin"), (X + chain, guard, "soft")]
    hit = blow("whirl", LIGHT, N.WHIRL_DAMAGE, quick=True)
    enter("whirl", call("light/hold"))
    state("whirl", held_back(W), at_t(1, sound("item.armor.equip_chain", 1.5, 1.1), sound("entity.player.attack.nodamage", 1.4, 0.7)), at_t(W + 1, sound("entity.player.attack.sweep", 1.5, 1.1)), at_t(W + 3, sound("entity.player.attack.sweep", 1.2, 1.3)),
          begun("whirl", starts, keys, W, X + chain), *[strike("whirl", t + 1, swept(keys[:3], t, 8, N.FOOT_CUT_GRIP, QUICK), N.BLADE_THICK, hit) for t in range(W + 1, X + 1)], linked(X + 2, 2, then="light/foot_next"), rests(X, one, chain, "walk"))
    fn("light/foot_whirl", enter("whirl"))

    W, X = N.BASH_WIND, N.BASH_WIND + N.BASH_TIME
    drawn_back = L((30, -40), (-30, 70), left=(-40, -50), twist=-40, head=(8, 35), legs=back, lift=-0.1)
    thrown = L((10, -30), (-50, 65), left=(0, -40), twist=55, head=(16, -45), legs=lunge)
    keys = [(W - 2, drawn_back, "out"), (W, drawn_back, "lin"), (W + 2, thrown, "out")] + after(X, thrown)
    hit = blow("bash", LIGHT, N.BASH_DAMAGE, quick=True)
    enter("bash", call("light/hold"))
    state("bash", held_back(W), at_t((1, W - N.CUT_LOCK), turn(N.FOOT_CUT_TURN)), at_t((2, W), go(-0.05)), at_t((W + 1, X), go(N.BASH_SPEED)), at_t(1, sound("item.armor.equip_netherite", 1.4, 1.5)), at_t(W + 1, sound("entity.player.attack.knockback", 1.4, 0.9)),
          begun("bash", starts, keys, W, X + chain), *[strike("bash", t, [(x, y, z) for z in (0.4, 0.95) for x in (-0.45, 0, 0.45) for y in (0.5, 1.3)], 0.4, hit) for t in range(W + 1, X + 2)], linked(X + 2, 0, then="light/foot_next"), rests(X, one, chain, "walk"))
    fn("light/foot_bash", enter("bash"))
    next_of_chain("light/foot_next", enter("heavy"), N.FOOT_MIX_LINK, call("light/foot_cut"), [(-600, 600, enter("bash")), enter("whirl")])
    return fore_end, aft_end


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
    quick = {k: fn("light/first_" + k, call("light/begin"), call("light/" + k)) for k in ("cut", "butt", "shoulder", "kick")}
    answers = dict(quick, cleave=enter("cleave"), sweep=enter("sweep"), rear=fn("pick_rear", "execute if score #reared kd matches 1 run return run " + quick["cut"], enter("rear", "scoreboard players set #reared kd 1", "tag @a remove kd_trodden")))
    a, b = N.SIDE_FROM * 10, N.BEHIND_FROM * 10
    hug = fn("pick_hug", "scoreboard players add #blows kd 1", bearing(), "execute if score #drink kd matches 1 run return run " + quick["cut"],
             "execute if score #side kd matches %d..%d run return run %s" % (-a, a, chosen("mix/front", N.MIX_FRONT, answers)),
             "execute if score #side kd matches %d..%d run return run %s" % (a, b, chosen("mix/right", N.MIX_RIGHT, answers)),
             "execute if score #side kd matches %d..%d run return run %s" % (-b, -a, chosen("mix/left", N.MIX_LEFT, answers)), chosen("mix/behind", N.MIX_BEHIND, answers))
    near = ["execute at %s if entity %s run return run %s" % (E["root"], prey_within(N.HUG), hug),
            "execute if score #off kd matches -450..450 at %s if entity %s run return run %s" % (E["root"], prey_within(N.NEAR), fn("pick_near",
                "scoreboard players add #blows kd 1", bearing(), "execute if score #drink kd matches 1 run return run " + quick["cut"], chosen("mix/reach", N.MIX_REACH, answers)))]
    state("ride", "scoreboard players set #from kd 0",
          "execute at %s if entity %s run scoreboard players set #far kd 0" % (E["root"], E["prey"][:-1] + ",distance=..8]"),
          "execute at %s unless entity %s run scoreboard players set #far kd 1" % (E["root"], E["prey"][:-1] + ",distance=..8]"),
          "execute if score #far kd matches 1 run " + turn(N.RIDE_TURN), "execute if score #far kd matches 0 run " + turn(N.RIDE_TURN, -N.ASIDE),
          "execute at %s unless entity %s run %s" % (E["root"], E["prey"][:-1] + ",distance=..%s]" % f(N.TOO_NEAR), go(N.RIDE_SPEED)),
          canter, hooves(7, 0.8, 0.95),
          "execute if score #drink kd matches 1 if score #off kd matches -600..600 at %s if entity %s run return run %s" % (
              E["root"], E["prey"][:-1] + ",distance=%s..]" % f(N.CHARGE_AT_DRINK), enter("charge_wind")),
          "execute if score #blows kd matches %d.. run return run %s" % (N.BLOWS_BEFORE_RIDING_OFF, enter("ride_off", "scoreboard players set #blows kd 0", "scoreboard players set #again kd 0")),
          "execute if score #again kd matches ..0 if score #off kd matches -500..500 at %s unless entity %s run return run %s" % (
              E["root"], E["prey"][:-1] + ",distance=..%s]" % f(N.CHARGE_FROM), enter("charge_wind")),
          near,
          )

    # the charge
    FILES["go/charge_wind"].extend(["scoreboard players set #again kd %d" % (N.CHARGE_AGAIN + N.CHARGE_WIND), "tag @a remove kd_ghosted", call("ghost/home")])
    couched = pose((20, -48), (-8, -11), left=(5, -30), head=(8, 0))
    wind = [(0, carry, "lin"), (6, pose((35, -20), (8, 100), head=(-6, 0)), "out"), (N.CHARGE_WIND - 8, couched, "soft"), (N.CHARGE_WIND, couched, "lin")]
    state("charge_wind", at_t((1, N.CHARGE_WIND - N.CHARGE_LOCK), turn(N.CHARGE_TURN)), poses("charge_wind", wind, 1, N.CHARGE_WIND),
          at_t(1, sound("entity.horse.angry", 1.6, 1.0)), ghosts_part(), at_t(8, sound("entity.horse.breathe", 1.6, 0.7)),
          *[at_t(t, sound("entity.horse.step", 1.4, 0.6), "execute at %s run particle minecraft:block{block_state:\"minecraft:dirt\"} ^ ^0.1 ^1.2 0.3 0.05 0.3 0 12" % E["root"]) for t in (12, 17, 22)],
          at_t(N.CHARGE_WIND - N.CHARGE_LOCK, "execute at %s run tp %s ~ ~ ~" % (E["prey"], E["mark"])),
          at_t(N.CHARGE_WIND, enter("charge_run", sound("entity.horse.gallop", 1.6, 1.2))))
    lance = [on_weapon(couched, s) for s in [0.8 + 0.55 * i for i in range(20)] if s <= N.WEAPON_LENGTH - N.WEAPON_GRIP]
    lance.append(on_weapon(couched, N.WEAPON_LENGTH - N.WEAPON_GRIP))
    chest = [(0, y, z) for z in (1.35, 0.6, -0.2, -1.0) for y in (0.45, 1.3)]
    charge_hit = blow("charge", HEAVY, N.CHARGE_DAMAGE, "at %s positioned ^ ^ ^-6" % SEEN)
    fn("hurt/charge", [touch(p, N.BLADE_THICK, charge_hit) for p in lance], [touch(p, 0.42, charge_hit) for p in chest],
       [touch((x, y, z + N.CHARGE_SPEED / 2), N.BLADE_THICK, charge_hit) for x, y, z in lance[-3:]])
    run = loop("charge", [dict(couched, lift=UP + 0.06 * math.sin(2 * math.pi * i / 6)) for i in range(6)])
    ghost_hit = blow("ghost", LIGHT, N.GHOST_DAMAGE, "at %s positioned ^ ^ ^-6" % SEEN, touched="kd_ghosted")
    fn("hurt/ghost", [touch(p, N.BLADE_THICK, ghost_hit) for p in lance], [touch(p, 0.42, ghost_hit) for p in chest], [touch((x, y, z + N.CHARGE_SPEED / 2), N.BLADE_THICK, ghost_hit) for x, y, z in lance[-3:]])
    running = [go(N.CHARGE_SPEED), run, call("ghost/ride"),
               ["execute at %s positioned ^%s ^ ^%s as @a[tag=kd_live,tag=!kd_ghosted,distance=..9] run function %s" % (SEEN, f(x), f(-z), own("hurt/ghost")) for x, z in LANES], hooves(3, 1.3, 1.2), "execute at %s as @a[tag=kd_live,tag=!kd_hit,distance=..9] run function %s" % (SEEN, own("hurt/charge")),
               "execute at %s run particle minecraft:block{block_state:\"minecraft:grass_block\"} ^ ^0.1 ^-1 0.4 0.05 0.4 0 6" % E["root"]]
    state("charge_run", "execute at %s unless entity %s run %s" % (E["root"], E["prey"][:-1] + ",distance=..%s]" % f(N.CHARGE_FIXED), turn(N.CHARGE_STEER)), running,
          "execute at %s positioned ^ ^ ^-60 if entity %s run return run %s" % (E["root"], E["mark"][:-1] + ",distance=..60]", fn("run_past", "scoreboard players set #state kd %d" % NUM["charge_past"], "scoreboard players set #t kd 0")),
          at_t(60, call("run_past")))
    past = max(1, round(N.CHARGE_PAST / N.CHARGE_SPEED))
    state("charge_past", running, at_t(past, call("ghost/gone"), enter("wheel", sound("entity.horse.breathe", 1.5, 0.8))))
    state("wheel", at_t((1, 6), go(N.CHARGE_SPEED * 0.5)), at_t((7, 999), go(N.WHEEL_SPEED), turn(N.WHEEL_TURN)),
          poses("wheel", [(0, couched, "lin"), (18, carry, "soft")], 1, 18), at_t((19, 999), amble), hooves(12, 0.6, 0.7),
          "execute if score #t kd matches %d.. if score #drink kd matches 1 run return run %s" % (N.WHEEL_LEAST, enter("ride")),
          at_t(N.WHEEL_TIME, enter("ride")))
    away, back = N.RIDE_OFF_TIME, N.RIDE_OFF_TIME + N.COME_ROUND_TIME
    state("ride_off", "execute if score #t kd matches 12..%d if score #drink kd matches 1 run scoreboard players set #t kd %d" % (away - 1, away), at_t((1, away), turn(N.RIDE_OFF_TURN, 180), go(N.RIDE_OFF_SPEED)), at_t((away + 1, back), turn(N.COME_ROUND_TURN), go(N.WHEEL_SPEED)), canter, hooves(5, 1.0, 1.05),
          "execute if score #t kd matches %d.. at %s if entity %s run return run %s" % (back, E["root"], E["prey"][:-1] + ",distance=..%s]" % f(N.CHARGE_AFTER_FROM), enter("ride")),
          at_t(back, enter("charge_wind")))

    fore_end, aft_end = lights(carry)

    # the long blows: one wind-up, two endings
    raised = pose((75, 42), (135, 32), head=(4, 14))
    raised_set = pose((78, 45), (140, 34), head=(4, 16))
    opening = [(0, carry, "lin"), (N.WIND - 5, raised, "out"), (N.WIND, raised_set, "lin")]
    follow = lambda to: at_t((1, to - N.WIND_LOCK), turn(N.WIND_TURN, -N.ASIDE))
    heard = at_t(1, sound("entity.horse.breathe", 1.2, 0.9), sound("item.armor.equip_netherite", 1.2, 0.7))
    end = N.WIND + N.SWEEP_TIME
    keys = opening + [(N.WIND + N.SWEEP_TIME * 0.35, pose((85, -5), (95, -20), head=(6, 14)), "in"), (end, pose((-25, -22), (-42, -25), head=(8, -14)), "lin"),
                      (end + 4, pose((-30, 0), (-55, 15), head=(4, -16)), "out"), (end + N.SWEEP_REST, carry, "soft")]
    hit = blow("sweep", LIGHT, N.SWEEP_DAMAGE)
    state("sweep", follow(N.WIND), heard, poses("sweep", keys, 1, end + N.SWEEP_REST), at_t(N.WIND + 1, sound("entity.player.attack.sweep", 1.6, 0.6)),
          *[strike("sweep", t, swept(keys, t, 4, N.WEAPON_GRIP), N.BLADE_THICK, hit) for t in range(N.WIND + 2, end + 1)],
          at_t(end + 1, "execute at %s if entity %s run return run %s" % (E["root"], E["prey"][:-1] + ",distance=..%s]" % f(N.BACK_NEAR), enter("back"))), at_t(end + N.SWEEP_REST, enter("ride")))
    # the same swing home again, for who is still there when the first has passed
    B, done = N.BACK_WIND, N.BACK_WIND + N.SWEEP_TIME
    held = pose((-32, 12), (-75, 26), head=(4, -20))
    back_keys = [(0, pose((-25, -22), (-42, -25), head=(8, -14)), "lin"), (B - 4, held, "out"), (B, dict(held, wpn=(-82, 28)), "lin"), (B + N.SWEEP_TIME * 0.4, pose((-25, -10), (-50, -18), head=(6, -14)), "in"),
                 (done, pose((75, -15), (88, -18), head=(6, 14)), "lin"), (done + 5, pose((85, 5), (105, 15), head=(4, 10)), "out"), (done + N.BACK_REST, carry, "soft")]
    hit = blow("backsweep", LIGHT, N.SWEEP_DAMAGE)
    state("back", at_t((1, B - N.WIND_LOCK), turn(N.WIND_TURN)), at_t(1, sound("item.armor.equip_netherite", 1.2, 0.9)), poses("back", back_keys, 1, done + N.BACK_REST), at_t(B + 1, sound("entity.player.attack.sweep", 1.6, 0.7)),
          *[strike("back", t, swept(back_keys, t, 4, N.WEAPON_GRIP), N.BLADE_THICK, hit) for t in range(B + 1, done + 1)], at_t(done + N.BACK_REST, enter("ride")))
    falls = N.WIND + N.CLEAVE_HANG
    end = falls + N.CLEAVE_TIME
    hang = pose((50, 72), (N.ASIDE + 180, 52), head=(10, 14))
    keys = opening + [(N.WIND + 6, hang, "out"), (falls, dict(hang, wpn=(N.ASIDE + 180, 49)), "lin"), (falls, dict(hang, wpn=(N.ASIDE, 131)), "lin"),
                      (end, pose((N.ASIDE, -18), (N.ASIDE, -39), head=(18, 14)), "in"), (end + 12, pose((N.ASIDE, -18), (N.ASIDE, -38), head=(18, 14)), "lin"),
                      (end + N.CLEAVE_REST, carry, "soft")]
    hit = blow("cleave", HEAVY, N.CLEAVE_DAMAGE)
    tip = on_weapon(play(keys, end), N.WEAPON_LENGTH - N.WEAPON_GRIP)
    state("cleave", follow(falls), heard, begun("cleave", {0: carry, 1: fore_end, 2: aft_end}, keys[1:], N.WIND - 5, end + N.CLEAVE_REST), at_t(falls + 1, sound("entity.player.attack.sweep", 1.8, 0.45)),
          *[strike("cleave", t, swept(keys, t, 7, N.WEAPON_GRIP), N.BLADE_THICK, hit) for t in range(falls + 1, end + 1)],
          at_t(end, sound("block.anvil.land", 0.6, 0.6), "execute at %s positioned ^%s ^ ^%s run particle minecraft:block{block_state:\"minecraft:dirt\"} ~ ~0.1 ~ 0.4 0.1 0.4 0.1 40" % (SEEN, f(tip[0]), f(tip[2]))),
          at_t(end + N.CLEAVE_REST, enter("ride")))

    # the horse kicks at what is behind it: its head goes down, it stamps, and its quarters come up
    K, end = N.KICK_WIND, N.KICK_WIND + N.KICK_TIME
    keys = [(0, carry, "lin"), (K - 3, pose((25, -30), (10, 84), left=(10, -25), head=(6, 30)), "out"), (K, pose((25, -30), (10, 86), left=(10, -25), head=(6, 34)), "lin"),
            (end, pose((25, -45), (10, 64), lift=UP + 0.3, ahead=0.2, head=(20, 20)), "out"), (end + N.KICK_REST, carry, "soft")]
    hit = blow("kick", LIGHT, N.KICK_DAMAGE, quick=True)
    side = [-N.KICK_HALF + 0.4 + i * (2 * N.KICK_HALF - 0.8) / 2 for i in range(3)]
    along = [N.KICK_FROM + 0.4 + i * (N.KICK_TO - N.KICK_FROM - 0.8) / 3 for i in range(4)]
    behind = "execute at %s run particle minecraft:%s" % (SEEN, "%s")
    state("kick", at_t((1, K - 2), turn(N.CUT_TURN, 180)), linked(K + N.KICK_TIME + 1, 0), at_t(1, sound("entity.horse.angry", 1.6, 1.3), "data modify entity %s EatingHaystack set value 1b" % E["horse"]), poses("kick", keys, 1, end + N.KICK_REST),
          *[at_t(t, sound("entity.horse.step_wood", 1.6, 0.6), *[behind % "block{block_state:\"minecraft:dirt\"}" + " ^%s ^0.1 ^-%s 0.2 0.05 0.2 0 10" % (x, f(N.KICK_FROM)) for x in ("0.4", "-0.4")]) for t in (2, 6)],
          at_t(K, "data modify entity %s EatingHaystack set value 0b" % E["horse"], sound("entity.player.attack.sweep", 1.6, 0.5)),
          *[strike("kick", t, [(x, y, -z) for z in along for x in side for y in (0.5, 1.3)], 0.4, hit) for t in range(K + 1, end + 1)],
          at_t(K + 2, [behind % "sweep_attack" + " ^%s ^%s ^-%s 0 0 0 0 1" % (x, y, z) for x in ("0.5", "-0.5") for y, z in (("0.7", "2.2"), ("1.2", "3.3"))], sound("entity.horse.gallop", 2, 0.6)),
          at_t(end + N.KICK_REST, enter("ride")))

    # the horse rears; its hooves send a ring out
    gather, up_for = 10, N.REAR_TIME - 4
    keys = [(0, carry, "lin"), (gather, pose((32, -30), (12, 74), left=(10, -20), head=(-6, 0)), "soft"), (gather + 6, pose((40, 5), (15, 70), left=(5, -20), lift=UP + 0.45, ahead=-0.75), "out"), (up_for, pose((40, 12), (15, 74), left=(5, -20), lift=UP + 0.5, ahead=-0.8), "lin"),
            (N.REAR_TIME, pose((25, -40), (10, 70), head=(10, 0)), "in"), (N.REAR_TIME + N.RING_REST, carry, "soft")]
    low = on_the_ground("ring", blow("ring", UNDER, N.RING_DAMAGE, "at %s positioned ^ ^ ^1.2" % E["root"]))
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
          strike("rear", N.REAR_TIME, [(x, y, 0.9 + 0.55 * i) for i in range(1 + round((N.HOOVES_REACH - 1.3) / 0.55)) for x in (-0.45, 0.45) for y in (0.4, 1.3)], 0.4, blow("hooves", HEAVY, N.HOOVES_DAMAGE, touched="kd_trodden")),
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
    fore_end, aft_end = foot_lights(P, guard)
    answers = {"chain": enter("chain"), "heavy": enter("heavy"), **{k: fn("light/first_foot_" + k, call("light/begin"), call("light/foot_" + k)) for k in ("cut", "whirl", "bash")}}
    state("walk", turn(N.WALK_TURN),
          "execute at %s if entity %s run %s" % (E["root"], prey("%s.." % f(N.RUN_FROM)), go(N.RUN_SPEED)),
          "execute at %s if entity %s run %s" % (E["root"], prey("1.8..%s" % f(N.RUN_FROM)), go(N.WALK_SPEED)),
          "execute at %s if entity %s run %s" % (E["root"], prey("%s.." % f(N.RUN_FROM)), running),
          "execute at %s unless entity %s run %s" % (E["root"], prey("%s.." % f(N.RUN_FROM)), walking),
          "scoreboard players operation #c kd = #t kd", "scoreboard players set #n kd 10", "scoreboard players operation #c kd %= #n kd",
          "execute if score #c kd matches 0 run " + sound("item.armor.equip_chain", 0.8, 0.7),
          "execute if score #drink kd matches 1 run scoreboard players set #leapt kd 0",
          "execute if score #leapt kd matches ..0 if score #off kd matches -300..300 at %s if entity %s run return run %s" % (
              E["root"], prey("%s..%s" % (f(N.LEAP_FROM), f(N.LEAP_TO))), enter("leap", "scoreboard players set #leapt kd %d" % N.LEAP_AGAIN)),
          "scoreboard players set #from kd 0", "execute at %s if entity %s run return run %s" % (E["root"], prey_within(N.FOOT_HUG), fn("pick_foot_hug", bearing(),
              "execute if score #side kd matches -600..600 run return run " + chosen("mix/foot_front", N.FOOT_MIX_FRONT, answers), chosen("mix/foot_side", N.FOOT_MIX_SIDE, answers))),
          "execute if score #off kd matches -400..400 at %s if entity %s run %s" % (E["root"], prey_within(N.FOOT_NEAR), fn("pick_foot", bearing(), chosen("mix/foot_reach", N.FOOT_MIX_REACH, answers))))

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
    slash, back_slash, heavy = blow("slash", LIGHT, N.FOOT_SLASH_DAMAGE), blow("backslash", LIGHT, N.FOOT_SLASH_DAMAGE), blow("heavy", HEAVY, N.FOOT_HEAVY_DAMAGE)
    follow = lambda a, b: at_t((a, b - N.FOOT_LOCK), turn(N.FOOT_TURN))
    struck_at = lambda clip, keys, a, b, n, h: [strike(clip, t, swept(keys, t, n, N.FOOT_GRIP), N.BLADE_THICK, h) for t in range(a + 1, b + 1)]
    fresh_blow = lambda t: at_t(t, "tag @a remove kd_hit")
    woosh = lambda t, p: at_t(t, sound("entity.player.attack.sweep", 1.5, p))
    thud = lambda t: at_t(t, sound("block.anvil.land", 0.5, 0.8), "execute at %s run particle minecraft:block{block_state:\"minecraft:dirt\"} ^ ^0.1 ^3.6 0.4 0.1 0.4 0.1 30" % SEEN)
    clink = at_t(1, sound("item.armor.equip_netherite", 1.3, 0.9))
    state("chain", clink, follow(1, A), follow(B + 1, C), follow(D + 1, H), at_t((A - 3, B), go(N.FOOT_STEP)), at_t((C - 3, D), go(N.FOOT_STEP)), at_t((H - 3, X), go(N.FOOT_STEP)),
          poses("chain", chain, 1, X + N.FOOT_REST), struck_at("chain", chain, A, B, 4, slash), fresh_blow(B + 1), struck_at("chain", chain, C, D, 4, back_slash), fresh_blow(D + 1), struck_at("chain", chain, H, X, 6, heavy),
          woosh(A + 1, 0.9), woosh(C + 1, 1.0), woosh(H + 1, 0.6), thud(X), at_t(X + N.FOOT_REST, enter("walk")))
    H = A + N.FOOT_HANG
    X = H + N.FOOT_HEAVY_TIME
    alone = opening + [(A + 6, over, "out"), (H, dict(over, wpn=(185, 45)), "lin"), (H, dict(over_b, wpn=(5, 135)), "lin"), (X, struck, "in"), (X + 10, struck, "lin"), (X + N.FOOT_SHORT_REST, guard, "soft")]
    state("heavy", clink, follow(1, H), at_t((H - 4, X), go(N.FOOT_STEP)), begun("heavy", {0: guard, 1: fore_end, 2: aft_end}, alone[1:], A - 4, X + N.FOOT_SHORT_REST), struck_at("heavy", alone, H, X, 6, heavy), woosh(H + 1, 0.6), thud(X),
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
    leap = on_the_ground("leap", blow("leap", HEAVY, N.LEAP_DAMAGE))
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


# ---------------------------------------------------------------- his balance

def balance():
    """Blows fill a gauge, and it empties by itself when he is left alone. Full, he is open for a while, mounted or on foot; after it nothing moves him for a time."""
    carry, guard = pose((25, -40), (10, 78)), pose((30, -40), (-12, 28), legs=(14, 4, -14, -4), lift=0.0, grip=N.FOOT_GRIP, left=(-15, -30))
    T, whole = N.OPEN_TIME, N.OPEN_TIME + N.OPEN_RISE
    sway = lambda p, x: dict(p, head=(p["head"][0], x), twist=x * 0.25)
    for name, rest, struck, hung, back in (
            ("reel", carry, pose((70, 30), (60, 20), left=(-50, 50), head=(-30, 10), lift=UP + 0.05, ahead=-0.25),
             pose((30, -78), (40, -14), left=(-5, -80), head=(52, 0), lift=UP - 0.06, ahead=0.12), "ride"),
            ("foot_reel", guard, pose((80, 30), (70, 20), left=(-60, 40), head=(-28, 0), lift=0.0, legs=(-20, 8, 24, -8), ahead=-0.25, grip=N.FOOT_GRIP),
             pose((30, -74), (50, -3), left=(-5, -80), head=(50, 0), legs=(72, 6, 72, -6), lift=-0.72 * N.RIDER_SIZE + 0.2, grip=N.FOOT_GRIP), "walk")):
        keys = [(0, rest, "lin"), (4, struck, "out"), (11, sway(hung, 10), "in")] + [(t, sway(hung, 16 * (-1) ** i), "soft") for i, t in enumerate(range(19, T, 9))] + [(T, hung, "soft"), (whole, rest, "soft")]
        state(name, at_t((1, 6), go(-0.06)), poses(name, keys, 1, whole),
              # three sparks go round over his head for as long as he is open
              ["execute if score #t kd matches ..%d at %s positioned ~ ~%s ~ rotated as %s run %s" % (T, E["rider"], f(2.35 * N.RIDER_SIZE), E["rider"], fn("balance/sparks", "scoreboard players operation #c kd = #t kd", "scoreboard players set #n kd 12", "scoreboard players operation #c kd %= #n kd",
                  ["execute if score #c kd matches %d rotated ~%d 0 run particle minecraft:%s ^ ^ ^0.75 0 0 0 0 1 force" % (i, i * 30 + k * 120, what) for i in range(12) for k in range(3) for what in ("wax_on", "electric_spark")]) if "balance/sparks" not in FILES else call("balance/sparks"))],
              [at_t(t, sound("item.armor.equip_chain", 1.2, 0.6)) for t in (14, 32)], ["data modify entity %s EatingHaystack set value 1b" % E["horse"]] if name == "reel" else [],
              at_t(T, sound("item.armor.equip_netherite", 1.8, 0.7), call("balance/found")), at_t(whole, enter(back)))
    lit = lambda on: ["data modify entity %s Glowing set value %db" % (E[x], on) for x in ("rider", "horse", "weapon")]
    fn("balance/found", "scoreboard players set #open kd 0", "scoreboard players set #bal kd 0", "scoreboard players set #sure kd %d" % N.OPEN_AGAIN, lit(0),
       "bossbar set %s:knight color red" % NAME, "bossbar set %s:knight name \"%s\"" % (NAME, WORDS["name"]), "bossbar set %s:balance value 0" % NAME)
    fn("balance/lost", "scoreboard players set #bal kd 0", "scoreboard players set #open kd 1", "scoreboard players add #breaks kd 1", swap(False),
       ["data modify entity %s EatingHaystack set value 0b" % E["horse"]],
       "execute if score #state kd matches %d..%d run %s" % (NUM["charge_wind"], NUM["charge_past"], call("ghost/gone")),
       ["team add kd_open", "team modify kd_open color gold"], ["team join kd_open %s" % E[x] for x in ("rider", "horse", "weapon")], lit(1),
       "bossbar set %s:knight color yellow" % NAME, "bossbar set %s:knight name \"%s\"" % (NAME, WORDS["open"]), "bossbar set %s:balance value %d" % (NAME, BALANCE),
       sound("item.shield.break", 2, 0.5), sound("block.bell.use", 2, 0.6), sound("block.anvil.land", 1, 0.7), sound("entity.iron_golem.damage", 2, 0.6),
       "execute at %s positioned ~ ~%s ~ run particle minecraft:explosion ~ ~ ~ 0 0 0 0 1 force" % (E["rider"], f(1.3 * N.RIDER_SIZE)),
       "execute at %s positioned ~ ~%s ~ run particle minecraft:wax_on ~ ~ ~ 0.5 0.6 0.5 8 50 force" % (E["rider"], f(1.3 * N.RIDER_SIZE)),
       ["title @a[tag=kd_live] times 0 12 8", "title @a[tag=kd_live] subtitle {\"text\":\"%s\",\"color\":\"gold\",\"bold\":true}" % WORDS["open"], "title @a[tag=kd_live] title \"\""],
       "execute if score #thrown kd matches 1 run return run " + enter("foot_reel"), enter("reel"))
    fn("balance/tipped", "scoreboard players operation #by kd = #tip kd", "scoreboard players set #tip kd 0",
       "execute if score #open kd matches 1 run return 0", "execute if score #sure kd matches 1.. run return 0",
       ["execute if score #state kd matches %d run return 0" % NUM[s] for s in ("patrol", "thrown", "dead")],
       "scoreboard players operation #bal kd += #by kd", "scoreboard players set #bal_t kd 0",
       "execute if score #bal kd matches %d.. run return run %s" % (BALANCE, call("balance/lost")))
    return ["execute if score #tip kd matches 1.. run " + call("balance/tipped"),
            "scoreboard players remove #sure kd 1", "scoreboard players add #bal_t kd 1",
            "execute if score #bal kd matches 1.. if score #bal_t kd matches %d.. run scoreboard players remove #bal kd %d" % (N.BALANCE_WAIT, N.BALANCE_BACK),
            "execute if score #open kd matches 0 store result bossbar %s:balance value run scoreboard players get #bal kd" % NAME]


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
    marks = ["root", "beat", "aim", "mark", "push"] + ["seen%d" % i for i in range(1, N.SEEN_LATE + 1)]
    here = "execute positioned {{pos:%s}} run " % ARENA
    lawn = lambda anchor, wide, deep: "execute positioned {{pos:%s}} run fill ~-%d ~-1 ~-%d ~%d ~-1 ~%d minecraft:grass_block" % (anchor, wide, deep, wide, deep)
    # the floors the engine lays where no piece is given are bare and edged; one row over each edge, all of it is grass. The field is laid strip by strip, as soon as somebody is near enough for the ground to be there
    half, strips = FIELD // 2 + 1, range(0, FIELD + 3, 16)
    fn("lawn", "execute if score #lawn kd matches %d run return 0" % (2 ** len(strips) - 1), lawn(CAMPED, CAMP // 2 + NOOK + 3, CAMP // 2 + 2),
       ["execute unless score #lawn_%d kd matches 1 positioned {{pos:%s}} store success score #lawn_%d kd run fill ~-%d ~-1 ~%d ~%d ~-1 ~%d minecraft:grass_block strict" % (i, ARENA, i, half, z - half, half, min(z + 15, FIELD + 2) - half) for i, z in enumerate(strips)],
       "scoreboard players set #lawn kd 0", ["execute if score #lawn_%d kd matches 1 run scoreboard players add #lawn kd %d" % (i, 2 ** i) for i, _ in enumerate(strips)])
    fn("make",
       "kill @e[tag=kd,type=!minecraft:player]",
       here + "summon minecraft:armor_stand ~ ~-20 ~ {Tags:[\"kd\",\"kd_fist\"],Marker:1b,Invisible:1b,NoGravity:1b,Silent:1b,Invulnerable:1b,CustomName:\"The Mounted Knight\"}",
       [here + x for i in range(len(LANES)) for x in (
           "summon minecraft:horse ~ ~-30 ~ {Tags:[\"kd\",\"kd_ghost\",\"kd_ghost_horse_%d\"],NoAI:1b,Silent:1b,Tame:1b,Invulnerable:1b,NoGravity:1b,PersistenceRequired:1b,attributes:[{id:\"minecraft:scale\",base:%s}],active_effects:[{id:\"minecraft:invisibility\",amplifier:0b,duration:-1,show_particles:0b}]}" % (i, f(N.HORSE_SIZE)),
           "summon minecraft:armor_stand ~ ~-30 ~ {Tags:[\"kd\",\"kd_ghost\",\"kd_ghost_rider_%d\"],Marker:1b,Invisible:1b,NoGravity:1b,ShowArms:1b,Silent:1b,Invulnerable:1b,attributes:[{id:\"minecraft:scale\",base:%s}]}" % (i, f(N.RIDER_SIZE)),
           "summon minecraft:item_display ~ ~-30 ~ {Tags:[\"kd\",\"kd_ghost_weapon_%d\"],item_display:\"none\",teleport_duration:3,view_range:3f,brightness:{sky:15,block:15}}" % i)],
       ["ride %s mount %s" % (g["weapon"], g["rider"]) for g in GHOST],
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
       ["scoreboard objectives add kd%s dummy" % o for o in ("", "_high", "_stag", "_thrown", "_drink", "_tired", "_set")], "scoreboard objectives add kd_block minecraft.custom:minecraft.damage_blocked_by_shield",
       "scoreboard players set #3600 kd 3600", "scoreboard players set #1000 kd 1000", "scoreboard players set #-1 kd -1", "scoreboard players set #drag kd 546", "scoreboard players set #unit kd %d" % round(hits.STEP * 1000000),
       "scoreboard players add #fresh kd 1", "scoreboard players add #lawn kd 0", call("lawn"), call("camp"),
       "execute store result score #n kd if entity @e[tag=kd,type=!minecraft:player]", "execute unless score #n kd matches %d run %s" % (len(marks) + 5 + 3 * len(LANES) + len(FLESH), call("make")),
       swap(False),
       "execute positioned {{pos:%s}} run tp %s ~ ~ ~%s 0 0" % (CAMPED, E["beat"], f(N.BEAT_FROM_FIRE)),
       "execute at %s run tp %s ~%s ~ ~ 0 0" % (E["beat"], E["root"], f(N.BEAT_RADIUS)),
       ["tp %s %s" % ("@e[type=minecraft:marker,tag=kd_seen%d" % i + ONE, E["root"]) for i in range(1, N.SEEN_LATE + 1)],
       "tag @a remove kd_hit", "tag @a remove kd_prey", "tag @a remove kd_live", "tag @a remove kd_ghosted", PARK % "kd_ghost", call("ghost/gone"),
       ["scoreboard players set #%s kd 0" % s for s in ("state", "t", "blows", "again", "leapt", "lost", "fell", "from", "more", "links", "ending", "wait", "drink", "gone", "ghosts", "reared", "thrown", "loose", "wound", "off", "far", *(("bal", "tip", "sure", "bal_t") if BALANCE else ()))],
       [call("balance/found"), "scoreboard players set #sure kd 0"] if BALANCE else [],
       "scoreboard players set #hp kd %d" % (N.HEALTH * 10),
       "bossbar add %s:knight \"%s\"" % (NAME, WORDS["name"]), "bossbar set %s:knight max %d" % (NAME, N.HEALTH * 10), "bossbar set %s:knight value %d" % (NAME, N.HEALTH * 10),
       "bossbar set %s:knight color red" % NAME, "bossbar set %s:knight visible false" % NAME,
       ["bossbar add %s:balance \"%s\"" % (NAME, WORDS["balance"]), "bossbar set %s:balance max %d" % (NAME, BALANCE), "bossbar set %s:balance color yellow" % NAME, "bossbar set %s:balance style notched_10" % NAME, "bossbar set %s:balance visible false" % NAME] if BALANCE else [],
       call("place"),
       "schedule function %s 1t" % own("tick"))

    fn("tick",
       "schedule function %s 1t" % own("tick"),
       "execute unless entity %s run return 0" % E["root"],
       "scoreboard players add #tick kd 1",
       "scoreboard players add @a kd_high 0", call("players"), call("camp_clicks"),
       "scoreboard players operation #c kd = #tick kd", "scoreboard players set #n kd 40", "scoreboard players operation #c kd %= #n kd", "execute if score #c kd matches 0 run " + call("lawn"),
       # who is in the fight
       "tag @a remove kd_live",
       "tag @a[gamemode=adventure] add kd_live",
       "execute positioned {{pos:%s}} run tag @a[distance=..%s] remove kd_live" % (CAMPED, f(N.SAFE_BY_FIRE)),
       "execute as @a[tag=kd_live] if data entity @s {Health:0.0f} run scoreboard players set #fell kd 1",
       "execute as @a[tag=kd_live] if data entity @s {Health:0.0f} run tag @s remove kd_live", "execute if entity @a[tag=kd_live] run scoreboard players set #fell kd 0",
       "execute as @a[tag=kd_live] store result score @s kd_high run data get entity @s Pos[1] 100",
       "scoreboard players remove @a[tag=kd_live] kd_high {{ground100}}",
       "execute if entity @a[tag=kd_live] run scoreboard players set #lost kd 0", "execute unless entity @a[tag=kd_live] run scoreboard players add #lost kd 1",
       "execute if score #state kd matches 1..%d if score #lost kd matches %d.. run return run %s" % (NUM["dead"] - 1, N.FORGET_TIME, call("fresh")),
       "execute if score #state kd matches 1..%d if score #fell kd matches 1 if score #lost kd matches %d.. run return run %s" % (NUM["dead"] - 1, N.FALLEN_TIME, call("fresh")),
       "scoreboard players add #gone kd 1", "execute at %s if entity @a[tag=kd_live,distance=..%s] run scoreboard players set #gone kd 0" % (E["root"], f(N.LEASH)),
       "execute if score #state kd matches 1..%d if score #gone kd matches %d.. run return run %s" % (NUM["dead"] - 1, N.LONG_GONE, call("fresh")),
       "tag @a[tag=kd_prey,tag=!kd_live] remove kd_prey",
       "execute if score #state kd matches %d run tag @a remove kd_prey" % NUM["ride"], "execute if score #state kd matches %d run tag @a remove kd_prey" % NUM["walk"],
       "execute unless entity @a[tag=kd_prey] at %s run tag @a[tag=kd_live,limit=1,sort=nearest] add kd_prey" % E["root"],
       "execute if score #state kd matches 0..%d run %s" % (NUM["dead"] - 1, call("wounds")),
       "scoreboard players set #drink kd 0", "execute if entity @a[tag=kd_prey,scores={kd_drink=1..}] run scoreboard players set #drink kd 1",
       "execute if score #ghosts kd matches 1.. run " + fn("ghosts_leave", "scoreboard players remove #ghosts kd 1", "execute if score #ghosts kd matches 0 run " + PARK % "kd_ghost"),
       "scoreboard players remove #again kd 1", "scoreboard players remove #leapt kd 1", "scoreboard players add #t kd 1",
       call("act"),
       call("place"),
       "bossbar set %s:knight players @a[tag=kd_live]" % NAME,
       ["bossbar set %s:balance players @a[tag=kd_live]" % NAME, "execute if score #state kd matches 1..%d run bossbar set %s:balance visible true" % (NUM["dead"] - 1, NAME), "execute unless score #state kd matches 1..%d run bossbar set %s:balance visible false" % (NUM["dead"] - 1, NAME)] if BALANCE and N.BALANCE_SHOWN else [])

    # what your blows did: the worst any one of his bodies took this tick
    fn("wounds",
       "execute as %s store result score @s kd run data get entity @s Health 10" % E["flesh"],
       "scoreboard players set #least kd 10240", "scoreboard players operation #least kd < %s kd" % E["flesh"],
       "scoreboard players set #wound kd 10240", "scoreboard players operation #wound kd -= #least kd",
       ["scoreboard players operation #tipped kd = #wound kd", "scoreboard players set #c kd %d" % N.WOUND_TIPS, "scoreboard players operation #tipped kd *= #c kd", "scoreboard players operation #tipped kd /= #1000 kd",
        "scoreboard players operation #tip kd += #tipped kd"] if BALANCE else [],
       # a fighter of the level's own says what its blow did, and no body has to be hurt for it
       ["scoreboard players operation #wound kd += #struck kd", "scoreboard players set #struck kd 0"] if hits.WITH else [],
       ["execute if score #open kd matches 1 run " + fn("open_wound", "scoreboard players set #c kd %d" % round(N.OPEN_HURTS * 100), "scoreboard players operation #wound kd *= #c kd", "scoreboard players set #c kd 100", "scoreboard players operation #wound kd /= #c kd")] if BALANCE else [],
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
               *swap(False), call("ghost/gone"), PARK % "kd_rearer", *[PARK % ("kd_" + tag) for tag, _, _, _, horse in FLESH if horse], enter("thrown"))),
           "execute if score #hp kd matches ..0 run " + enter("dead", "bossbar set %s:knight value 0" % NAME,
               "tellraw @a {\"text\":\"%s\",\"color\":\"gold\"}" % WORDS["down"])),
       balance() if BALANCE else [])

    fn("act", ["execute if score #state kd matches %d run return run %s" % (NUM[s], call("do/" + s)) for s in STATES])

    fn("place",
       "execute if score #state kd matches 1..%d run bossbar set %s:knight visible true" % (NUM["dead"] - 1, NAME),
       "execute if score #thrown kd matches 0 at %s run tp %s ~ ~ ~ ~ 0" % (E["root"], E["horse"]),
       "execute if score #thrown kd matches 0 at %s run tp %s ~ ~ ~ ~ 0" % (E["root"], E["rearer"]),
       # a horse standing on grass takes to grazing by itself, and its head goes down only when it is about to kick
       ["execute if score #thrown kd matches 0 run data modify entity %s Health set value 1024f" % E[h] for h in ("horse", "rearer")],
       ["execute unless score #state kd matches %d %srun data modify entity %s EatingHaystack set value 0b" % (NUM["kick"], "unless score #state kd matches %d " % NUM["reel"] if BALANCE else "", E[h]) for h in ("horse", "rearer")],
       ["execute if score #open kd matches 1 unless score #state kd matches %d..%d run %s" % (NUM["reel"], NUM["foot_reel"], call("balance/found"))] if BALANCE else [],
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


SETS = [("bare", "No armour", None), ("iron", "Iron", "iron"), ("diamond", "Diamond", "diamond"), ("netherite", "Netherite", "netherite")]
PIECES = (("head", "helmet"), ("chest", "chestplate"), ("legs", "leggings"), ("feet", "boots"))


def camp():
    """Four stands beside the camp, each with a set of armour on it; a click on one is a change into it."""
    places = [(-5, 3.5, -60), (-5, 1.5, -80), (5, 1.5, 80), (5, 3.5, 60)]
    count = 3 * len(SETS)
    lines = []
    for (key, label, metal), (x, z, yaw) in zip(SETS, places):
        at = "execute positioned {{pos:%s}} run summon minecraft:%s ~%s ~%s ~%s " % (CAMPED, "%s", f(x), "%s", f(z))
        worn = ",".join("%s:{id:\"minecraft:%s_%s\",count:1}" % (slot, metal, piece) for slot, piece in PIECES) if metal else ""
        lines += [at % ("armor_stand", "") + "{Tags:[\"kd_camp\"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,DisabledSlots:4144959,Rotation:[%sf,0f],equipment:{%s}}" % (f(yaw), worn),
                  at % ("interaction", "") + "{Tags:[\"kd_camp\",\"kd_set\",\"kd_set_%s\"],width:1.3f,height:2.2f,response:1b}" % key,
                  at % ("text_display", "2.3") + "{Tags:[\"kd_camp\"],text:\"%s\",billboard:\"center\"}" % label]
        fn("wear/" + key, ["item replace entity @s armor.%s with minecraft:%s" % (slot, "%s_%s" % (metal, piece) if metal else "air") for slot, piece in PIECES],
           "execute at @s run playsound minecraft:item.armor.equip_%s player @a ~ ~ ~ 1 1" % (metal or "leather"), "title @s actionbar \"%s\"" % label)
    fn("camp", "execute store result score #n kd if entity @e[tag=kd_camp]", "execute if score #n kd matches %d run return 0" % count, "kill @e[tag=kd_camp]", lines)
    fn("camp_clicks", ["execute as @e[type=minecraft:interaction,tag=kd_set_%s] if data entity @s %s on %s run %s" % (key, what, who, call("wear/" + key)) for key, _, _ in SETS for what, who in (("interaction", "target"), ("attack", "attacker"))],
       ["execute as @e[type=minecraft:interaction,tag=kd_set] run data remove entity @s %s" % what for what in ("interaction", "attack")])


def write(ground):
    for d in ("content", "beyond"):
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)
    mounted()
    footed()
    frame()
    camp()
    hits.write(fn, call, own, f)
    return put(ground)


def put(ground):
    """The files as they now stand; a level that has added to them since calls it again."""
    for name, lines in FILES.items():
        path = os.path.join(OUT, name + ".mcfunction")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as h:
            h.write("\n".join(lines).replace("{{ground100}}", str(ground * 100)).replace("{{ground}}", str(ground)).replace("{{ns}}", NAME) + "\n")
    # what the engine is given to read: the one function its documents run, which the laying-over replaces, and the places the others name
    doors = {"fresh": ["scoreboard objectives add kd dummy", "scoreboard players set #door kd 1"],
             "places": ["scoreboard objectives add kd dummy"] + ["execute positioned {{pos:%s}} run scoreboard players set #place kd 0" % a for a in (ARENA, CAMPED)]}
    for name, lines in doors.items():
        path = os.path.join(ROOT, "content", "function", "knight", name + ".mcfunction")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as h:
            h.write("\n".join(lines) + "\n")
    return len(FILES), sum(map(len, FILES.values()))
