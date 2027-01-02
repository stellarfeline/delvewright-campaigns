"""Turns the actions of `moves.py` into functions. One player has one action, in one tick of it; everything the action does is a line at its tick.

Scores of a player: cs_act the action, cs_t its tick, cs_open_b and cs_open_r whether a blow or a roll may begin now, cs_want what was pressed and is
remembered (1 blow, 2 roll) for cs_want_t ticks more, cs_safe nothing touches them, cs_hold the clock stands still, cs_steady nothing staggers them."""
import math

import combat_numbers as N
import look
from moves import ACTIONS, HITS, last
from out import NAME, at_t, call, dump, f, flat, fn, say, sound, touch

S = lambda name: "@s cs_" + name
WAYS = {1: 0, 9: 45, 8: 90, 10: 135, 2: 180, 6: -135, 4: -90, 5: -45}   # the keys held, forward 1, back 2, left 4, right 8, and how far to the right of your look that is
SPEED, DUCK = "minecraft:movement_speed", "minecraft:scale"
PUSHED = "@e[type=minecraft:marker,tag=cs_push,limit=1,sort=arbitrary]"
STEP = 0.01   # blocks a tick for each level of a throwing enchantment
AXES = {"left": (1, 0, 0), "right": (-1, 0, 0), "up": (0, 1, 0), "down": (0, -1, 0), "ahead": (0, 0, 1), "back": (0, 0, -1)}
CHOICES = ("blow", "key", "style", "weight", "far") + (("mode",) if hasattr(N, "SWITCHED") else ())
PLAYER = ["act", "t", "chain", "kind", "open_b", "open_r", "want", "want_t", "want_d", "safe", "hold", "steady", "landed", "wind", "stam", "idle", "dir", "down", "worn", "rf", "rb", "rl", "rr", "rf_t", "rb_t", "rl_t", "rr_t", "any_t", "keys_was", "fast", "gap", "turned", "quiet", "sneak_t", "sneak_used", "jump_was", "run", "runkey", "braked", "pend", "pend_k",
          "frame", "frame_shown", "mode", "mode_shown", "sips", "sips_t", "blow", "key", "style", "weight", "far", "say", "clicks", "rolls", "dodged", "wounds", "went", "bar", "own", "lift"]
GUARDS = hasattr(N, "GUARD_BACK")      # the fighter has a shield
PLAYER += (["guard"] if GUARDS else []) + (["hard", "ran"] if hasattr(N, "BIG") else [])
LAND = None      # what a blow does to the body it touches: a level that has somebody to strike puts its own here, a function of the action that gives the lines


def throw():
    """The throw: #along and #up in thousandths of a block a tick, along the way the function is called facing. The game's own impulse is given in the frame of the
    player's look, so the wanted way is laid out on its three axes; the six one-way impulses are worn for one tick as an enchantment whose levels are scores."""
    for way, d in AXES.items():
        dump(("enchantment", "fight", way + ".json"), {
            "description": {"text": "Thrown"}, "supported_items": "minecraft:stick", "weight": 1, "max_level": 255, "anvil_cost": 1, "slots": ["any"],
            "min_cost": {"base": 1, "per_level_above_first": 0}, "max_cost": {"base": 1, "per_level_above_first": 0},
            "effects": {"minecraft:tick": [{"effect": {"type": "minecraft:apply_impulse", "direction": d, "coordinate_scale": [1, 1, 1],
                                                       "magnitude": {"type": "minecraft:linear", "base": STEP, "per_level_above_first": STEP}}}]}})
    read = lambda name: ["execute store result score #%s%d cs run data get entity %s Pos[%d] 1000" % (name, i, PUSHED, i) for i in range(3)]
    less = lambda name: ["scoreboard players operation #%s%d cs -= #o%d cs" % (name, i, i) for i in range(3)]
    ground = "execute if predicate %s:fight/on_ground run " % NAME
    fn("throw",
       "execute at @s run tp %s ~ ~ ~" % PUSHED, read("o"), "execute positioned as @s rotated ~ 0 run tp %s ^ ^ ^1" % PUSHED, read("w"), less("w"),
       [x for i in (0, 2) for x in ("scoreboard players operation #w%d cs *= #along cs" % i, "scoreboard players operation #w%d cs /= #1000 cs" % i)],
       # the server moves its own copy of the player once before it tells the client, and that takes the ground's drag, or the air's, and the fall off it: what is lost is added beforehand
       [x for i in (0, 2) for x in ("scoreboard players operation #w%d cs *= #1000 cs" % i, "scoreboard players set #drag cs 910", ground + "scoreboard players set #drag cs 546", "scoreboard players operation #w%d cs /= #drag cs" % i)],
       "scoreboard players operation #w1 cs = #up cs", "scoreboard players add #w1 cs 80", ground + "scoreboard players add #w1 cs 78",
       [x for name, where in (("x", "^1 ^ ^"), ("y", "^ ^1 ^"), ("z", "^ ^ ^1")) for x in (
           "execute at @s run tp %s %s" % (PUSHED, where), *read("a"), *less("a"), *("scoreboard players operation #a%d cs *= #w%d cs" % (i, i) for i in range(3)),
           "scoreboard players operation #a0 cs += #a1 cs", "scoreboard players operation #a0 cs += #a2 cs", "scoreboard players operation #a0 cs /= #step cs",
           "scoreboard players operation #+%s cs = #a0 cs" % name, "scoreboard players operation #-%s cs = #a0 cs" % name, "scoreboard players operation #-%s cs *= #-1 cs" % name,
           *("execute if score #%s%s cs matches ..0 run scoreboard players set #%s%s cs 0" % (s, name, s, name) for s in "+-"))],
       'item replace entity @s saddle with minecraft:stick[minecraft:equippable={slot:"saddle",equip_sound:"minecraft:intentionally_empty"},minecraft:enchantments={"minecraft:vanishing_curse":1}]',
       'item modify entity @s saddle {"function":"minecraft:set_enchantments","enchantments":{%s}}' % ",".join(
           '"%s:fight/%s":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#%s"},"score":"cs"}' % (NAME, way, who)
           for way, who in (("left", "+x"), ("right", "-x"), ("up", "+y"), ("down", "-y"), ("ahead", "+z"), ("back", "-z"))),
       "scoreboard players set %s 2" % S("worn"))


def impulse(push):
    return ["scoreboard players set #along cs %d" % round(push[0] * 1000), "scoreboard players set #up cs %d" % round(push[1] * 1000)]


def modifier(what, share):
    return ["attribute @s %s modifier remove %s:act" % (what, NAME), "attribute @s %s modifier add %s:act %s add_multiplied_total" % (what, NAME, f(share - 1))]


def strike(a):
    """One tick of the blade: everything that can be struck and stands within reach is held against points along the arc that is drawn."""
    s = a["shape"]
    side = 1 if s["from"] == "right" else -1
    far = s["reach"] - s["thick"]
    spokes, rings = math.ceil(math.radians(s["degrees"]) * far / 0.5) + 1, math.ceil((far - 0.6) / 0.5) + 1
    name = "shape/" + a["name"]
    fn(name, [touch((-r * math.sin(w), side * r * math.sin(w) * math.tan(math.radians(s["slant"])), r * math.cos(w)), s["thick"], call("land/" + a["name"]))
              for w in (math.radians(s["degrees"] * (i / (spokes - 1) - 0.5)) for i in range(spokes)) for r in (0.6 + (far - 0.6) * j / (rings - 1) for j in range(rings))])
    return fn("strike/" + a["name"], "tag @s add cs_me", "execute if score %s matches 0 at @s positioned ~ ~%s ~ as @e[tag=cs_target,distance=..%s] run %s" % (S("landed"), f(s["high"]), f(s["reach"] + 2), call(name)), "tag @s remove cs_me")


def land(a):
    """What the one it touches gets: run as them. The striker is the one with the tag cs_me."""
    h = a["hit"]
    me = "@a[tag=cs_me]"
    if LAND:
        fn("land/" + a["name"], "execute if score @a[tag=cs_me,limit=1] cs_landed matches 1 run return 0", "scoreboard players set %s cs_landed 1" % me, "scoreboard players set %s cs_hold %d" % (me, h["stop"]), LAND(a))
        return
    fn("land/" + a["name"], "scoreboard players set %s cs_landed 1" % me, "scoreboard players set %s cs_hold %d" % (me, h["stop"]),
       "execute if entity @s[tag=cs_post_body] run return run " + call("clang"),
       "scoreboard players set #stop cs %d" % h["stop"], "scoreboard players set #from_right cs %d" % (1 if a["shape"]["from"] == "right" else 0),
       "execute store result score #before cs run data get entity @s Health 10", "damage @s %s %s:blow by @a[tag=cs_me,limit=1]" % (f(h["damage"]), NAME),
       "execute store result score #after cs run data get entity @s Health 10", "scoreboard players operation #before cs -= #after cs", "scoreboard players operation #before cs /= #10 cs",
       "scoreboard players operation #last_wound cs = #before cs", "scoreboard players add #landed cs 1", "data modify entity @s Health set value 1000f", call("recoil"))


def compiled(a):
    """One action: how it starts, and every tick of it."""
    name, end, lines = a["name"], last(a), []
    at = lambda t, *c: lines.extend(at_t("@s cs_t", t, *c))
    # `own`: the client began this blow with a swing of its own, which it does only for a click that found the arm at rest
    start = [call("drop"), "scoreboard players set %s 0" % S("own"), "execute if score #direct cs matches 1 if score %s matches 0 run scoreboard players set %s 1" % (S("chain"), S("own")) if a.get("chain") in ("first", "big") else [], "scoreboard players set %s %d" % (S("act"), a["id"]), ["scoreboard players set %s %d" % (S(k), v) for k, v in (
        ("t", 0), ("hold", 0), ("open_b", 0), ("open_r", 0), ("landed", 0), ("want", 0), ("kind", {"blow": 1, "roll": 2, "reaction": 3}[a["kind"]]), ("chain", {"first": 1, "second": 2, "big": 3}.get(a.get("chain"), 0)),
        ("wind", 1 if a["kind"] == "blow" and a["startup"] else 0))]]
    if a["cost"]:
        start += ["scoreboard players remove %s %d" % (S("stam"), a["cost"]["stamina"]), "execute if score %s matches ..0 run scoreboard players set %s 0" % (S("stam"), S("stam")), "scoreboard players set %s 0" % S("idle")]
        start += ["execute if score %s matches 0 run scoreboard players set %s %d" % (S("stam"), S("idle"), N.STAMINA_WAIT - N.STAMINA_EMPTY)] if hasattr(N, "STAMINA_EMPTY") else []     # spent to nothing: out of breath
    if "start" in a["sound"]:
        start.append("execute at @s run " + sound(*a["sound"]["start"]))
    if a.get("nod"):
        start.append("execute at @s run rotate @s ~ ~%s" % f(a["nod"]))     # from your own look: the beam's way is what is around here
    if a["kind"] != "blow":
        start.append(call("sip_stopped"))
    if GUARDS and a["kind"] != "reaction":
        start.append(call("shield_down"))
    if "hard" in a:
        at(a["hard"][0], "scoreboard players set %s 1" % S("hard")), at(a["hard"][1] + 1, "scoreboard players set %s 0" % S("hard"))
    if a["kind"] == "blow":
        land(a)
        hit = strike(a)
        first = ["scoreboard players set %s 0" % S("wind"), "execute at @s run " + sound(*a["sound"]["active"]), "execute at @s run " + look.arc(a), hit]
        for t in range(a["startup"], a["startup"] + a["active"]):
            cmds = first if t == a["startup"] else [hit]
            start.extend(cmds) if t == 0 else at(t, *cmds)
    for m in a.get("motion", []):
        if m.get("along") == "look":
            at(m["at"], "execute if score %s matches 1 at @s rotated ~ 0 run %s" % (S(m["if"]), fn("go/" + name, impulse(m["impulse"]), call("throw"))))
        elif "impulse" in m:
            go = fn("go/" + name, impulse(m["impulse"]), ["execute if score %s matches %d at @s rotated ~%s 0 run return run %s" % (S("went"), k, f(w), call("throw")) for k, w in WAYS.items()],
                    "execute at @s rotated ~180 0 run " + call("throw"))
            at(m["at"], go)
        else:
            on = modifier(SPEED, m["speed"])
            start.extend(on) if m["at"] == 0 else at(m["at"], *on)
            if m["until"] < end:
                at(m["until"], "attribute @s %s modifier remove %s:act" % (SPEED, NAME))
    if "windows" in a:
        on, off = a["windows"]["invulnerable"]
        at(on, "scoreboard players set %s 1" % S("safe"))
        at(off + 1, "scoreboard players set %s 0" % S("safe"))
    if a["kind"] == "roll":
        for t in (1, 3, 5):
            at(t, "execute at @s run particle minecraft:dust_plume ~ ~0.1 ~ 0.25 0.02 0.25 0.02 8")
    if a.get("duck", (1,))[0] != 1:
        size, on, off = a["duck"]
        at(on, *modifier(DUCK, size))
        at(off, "attribute @s %s modifier remove %s:act" % (DUCK, NAME))
    for own in (0, 1) if a.get("chain") in ("first", "big") else (None,):
        for t, frame in look.track(a, bool(own)):
            put = "%sscoreboard players set %s %d" % ("" if own is None else "execute if score %s matches %d run " % (S("own"), own), S("frame"), frame)
            start.append(put) if t == 0 else at(t, put)
    for c in a["cancels"]:
        at(c["from"], "scoreboard players set %s 1" % S({"blow": "open_b", "roll": "open_r"}[c["into"]]), *([call("shield_up")] if GUARDS and c["into"] == "roll" else []))
    at((end + 1, None), *(["scoreboard players set %s %d" % (S("steady"), a["steady"])] if "steady" in a else []), call("free"))
    fn("start/" + name, start)
    fn("act/" + name, lines)


def pick(kind, **also):
    """Lines that start the action of this kind which the player's choices at the camp name."""
    out = []
    for a in ACTIONS.values():
        if a["kind"] != kind or any(a.get(k) != v for k, v in also.items()):
            continue
        tests = {"weight": a["when"]["weight"]}
        if kind == "blow":
            tests["blow"] = "ABC".index(a["when"]["blow"])
        else:
            tests.update({"thrown": {}, "burst": {"style": 1}, "leap": {"lift": 1}}[a["when"]["style"]])     # the leap only where the key has lifted the body; the throw is what is left
        out.append("execute %s run return run %s" % (" ".join("if score %s matches %d" % (S(k), v) for k, v in sorted(tests.items())), call("start/" + a["name"])))
    return sorted(out, key=lambda line: -line.count("if score"))     # the narrower first


def read_keys(keys, held):
    """What the player asks for with the keys. The server learns the keys once a tick, as they last were: of two changes that arrive within one tick only the
    later is seen, so a short let-go between two taps, or a whole short tap, can be missing. How fast the player's own game moved them in its last tick comes
    with it, and shows what is missing: walking only ever gets faster, so a step slower than holding the key gives was a key let go, and a body that gets
    faster with no key seen down was a tap."""
    K, V = ("rf", "rb", "rl", "rr"), (1, 2, 4, 8)
    later = N.DOUBLE_TAP
    wish = fn("wish", "execute if score %s matches 1.. run return 0" % S("quiet"),
              "scoreboard players set %s 2" % S("want"), "scoreboard players set %s %d" % (S("want_t"), N.REMEMBERED + 1), "scoreboard players operation %s = %s" % (S("want_d"), S("dir")),
              "execute if score %s matches 0 run scoreboard players operation %s = #tapped cs" % (S("dir"), S("want_d")),
              # one asking is one roll: everything seen so far is used up, and what is still on its way of the same press asks for nothing
              "scoreboard players set %s %d" % (S("quiet"), N.ASKED_ONCE), "scoreboard players set %s 1" % S("sneak_used"), ["scoreboard players set %s 99" % S(k + "_t") for k in K], "scoreboard players set %s 99" % S("any_t"), "scoreboard players set %s 0" % S("gap"))
    asked = lambda v: ["scoreboard players set #tapped cs %d" % v, wish]
    # how fast the player's own game moved them in its last tick, in steps of 0.005 blocks
    for i in range(64):
        dump(("predicate", "fight", "fast", "%d.json" % i), {"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"movement": {"horizontal_speed": {"min": round(i * 0.1 - 0.02, 3)}}}})
    fast = lambda i: "execute if predicate %s:fight/fast/%d run " % (NAME, i)
    fn("fast", "scoreboard players set #v cs 0", [fast(8 * i) + "scoreboard players set #v cs %d" % (8 * i) for i in range(1, 8)],
       ["execute if score #v cs matches %d run return run %s" % (8 * i, fn("fast_%d" % i, [fast(8 * i + k) + "scoreboard players set #v cs %d" % (8 * i + k) for k in range(1, 8)])) for i in range(8)])
    tap = []
    for k, v, other in zip(K, V, (1, 0, 3, 2)):
        tap.append("execute if score #%s cs matches 1 if score %s matches 0 run %s" % (k, S(k), fn("tap_" + k,
            "scoreboard players set %s 99" % S(K[other] + "_t"),      # the other way between two taps of this one: walking back and forth
            "execute if score %s matches 4.. run scoreboard players set %s 3" % (S("fast"), S("turned")),      # pressed on the move: for three ticks the old way is still being lost, and slower means nothing
            "scoreboard players operation #since cs = %s" % S(k + "_t"), "execute if score %s < #since cs run scoreboard players operation #since cs = %s" % (S("any_t"), S("any_t")), "scoreboard players set %s 99" % S("any_t"),
            "execute if score #since cs matches ..%d run return run %s" % (later, fn("tapped_" + k, asked(v))), "scoreboard players set %s 0" % S(k + "_t"))))
    latest = [x for k, v in zip(K, V) for x in ("execute if score %s < #since cs run scoreboard players set #tapped cs %d" % (S(k + "_t"), v), "execute if score %s < #since cs run scoreboard players operation #since cs = %s" % (S(k + "_t"), S(k + "_t")))]
    newest = ["scoreboard players set #since cs %d" % (later + 1), "scoreboard players set #tapped cs 0", latest]
    fn("taps", "execute store result score #ground cs if predicate %s:fight/on_ground" % NAME, call("fast"),
       tap,
       # a tap nobody saw: faster, and no key down in this tick or the last
       "scoreboard players operation #faster cs = #v cs", "scoreboard players operation #faster cs -= %s" % S("fast"),
       "execute if score %s matches 0 if score %s matches 0 if score #ground cs matches 1 if score #keys cs matches 0 if score %s matches 0 if score #faster cs matches 2.. run %s" % (S("act"), S("worn"), S("keys_was"), fn("unseen",
           newest, "execute if score #tapped cs matches 1.. run return run " + wish, "execute if score #faster cs matches 5.. run scoreboard players set %s 0" % S("any_t"))),
       # a let-go nobody saw: slower than one more tick of holding the key gives (0.546 of the last, and 0.098), and in the next tick free again, which a wall would not let you be
       "scoreboard players operation #hold cs = %s" % S("fast"), "scoreboard players operation #hold cs *= #546 cs", "scoreboard players operation #hold cs /= #1000 cs", "scoreboard players add #hold cs 18",
       "execute if score %s matches 1 unless score #v cs = %s run %s" % (S("gap"), S("fast"), fn("gap_sure", "scoreboard players set %s 0" % S("gap"),
           newest, "execute if score #keys cs = %s if score #v cs < #hold cs run return 0" % S("keys_was"), "execute if score #tapped cs matches 1.. run " + wish)),
       "execute if score %s matches 0 if score %s matches 0 if score #ground cs matches 1 if score %s matches 0 if score #keys cs matches 1.. if score #keys cs = %s unless score #v cs = %s if score #v cs matches 15.. if score #v cs < #hold cs run scoreboard players set %s 1" % (S("act"), S("worn"), S("turned"), S("keys_was"), S("fast"), S("gap")),
       # forward twice: the player's own game counts that itself and begins to sprint, and no sprint key is down
       "execute if score #run cs matches 1 if score %s matches 0 if score #runkey cs matches 0 if score %s matches 0 run %s" % (S("run"), S("runkey"), call("tapped_rf")),
       "scoreboard players operation %s = #v cs" % S("fast"))
    fn("unasked_run", "execute if score #run cs matches 0 run return run " + fn("run_over", "scoreboard players set %s 0" % S("braked"), "attribute @s %s modifier remove %s:run" % (SPEED, NAME)),
       "execute if score #runkey cs matches 1 run return run " + call("run_over"),
       # begun without its key: the legs go at a walk, whatever the player's own game calls it
       "execute if score %s matches 0 run %s" % (S("run"), fn("brake", "scoreboard players set %s 1" % S("braked"), "attribute @s %s modifier remove %s:run" % (SPEED, NAME), "attribute @s %s modifier add %s:run %s add_multiplied_total" % (SPEED, NAME, f(1 / 1.3 - 1)))))
    dump(("predicate", "fight", "sprint.json"), {"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"type_specific": {"type": "minecraft:player", "input": {"sprint": True}}}})
    dump(("predicate", "fight", "running.json"), {"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"flags": {"is_sprinting": True}}})
    fn("sneaks", "execute if score #sneak cs matches 1 if score %s matches 0 run %s" % (S("down"), fn("sneak_begins", "scoreboard players set %s 0" % S("sneak_used"), "scoreboard players set %s 0" % S("sneak_t"))),
       "execute if score %s matches 1 run return 0" % S("sneak_used"),
       # let go again at once, with no direction: a step back
       ["execute if score #sneak cs matches 0 if score %s matches 1 if score %s matches 0 if score %s matches ..%d run return run %s" % (S("down"), S("dir"), S("sneak_t"), N.STEP_BACK_TAP, wish)] if hasattr(N, "STEP_BACK_TAP") else [],
       "execute if score %s matches 0 run return 0" % S("dir"),
       "execute if score #sneak cs matches 1 if score %s matches ..%d run return run %s" % (S("sneak_t"), N.SNEAK_FIRST, wish), "execute if score %s matches ..%d run %s" % (S("sneak_t"), N.SNEAK_TAPPED, wish))
    fn("keys", "scoreboard players set %s 0" % S("dir"), ["scoreboard players operation #runkey_was cs = %s" % S("runkey")] if hasattr(N, "BIG") else [],
       [x for k, r, v in zip(keys, K, V) for x in ("execute store result score #%s cs if predicate %s:fight/%s" % (r, NAME, k), "execute if score #%s cs matches 1 run scoreboard players add %s %d" % (r, S("dir"), v))],
       "scoreboard players operation #keys cs = %s" % S("dir"),
       ["execute if score %s matches %d run scoreboard players set %s %d" % (S("dir"), a, S("dir"), b) for a, b in ((3, 0), (7, 4), (11, 8), (12, 0), (13, 1), (14, 2), (15, 0))],
       ["scoreboard players add %s 1" % S(k) for k in ("rf_t", "rb_t", "rl_t", "rr_t", "any_t", "sneak_t")], ["execute if score %s matches 1.. run scoreboard players remove %s 1" % (S(k), S(k)) for k in ("quiet", "turned")],
       "execute store result score #jump cs if predicate %s:fight/jump" % NAME, "execute store result score #sneak cs if predicate %s:fight/sneak" % NAME,
       "execute store result score #run cs if predicate %s:fight/running" % NAME, "execute store result score #runkey cs if predicate %s:fight/sprint" % NAME, "scoreboard players set #tapped cs 0",
       "execute if score %s matches 0 if score #jump cs matches 1 if score %s matches 0 run %s" % (S("key"), S("jump_was"), wish),
       "execute if score %s matches 1 run %s" % (S("key"), call("sneaks")), "execute if score %s matches 3 run %s" % (S("key"), call("sneaks")),
       "execute if score %s matches 2.. run %s" % (S("key"), call("taps")), "execute if score %s matches 2.. run %s" % (S("key"), call("unasked_run")),
       ["scoreboard players operation %s = #%s cs" % (S(to), what) for to, what in (("rf", "rf"), ("rb", "rb"), ("rl", "rl"), ("rr", "rr"), ("keys_was", "keys"), ("down", "sneak"), ("jump_was", "jump"), ("run", "run"), ("runkey", "runkey"))])


def player():
    for a in ACTIONS.values():
        compiled(a)
    fn("advance", "execute if score %s matches 1.. run return run scoreboard players remove %s 1" % (S("hold"), S("hold")), "scoreboard players add %s 1" % S("t"),
       ["execute if score %s matches %d run return run %s" % (S("act"), a["id"], call("act/" + a["name"])) for a in ACTIONS.values()])
    fn("drop", "attribute @s %s modifier remove %s:act" % (SPEED, NAME), "attribute @s %s modifier remove %s:act" % (DUCK, NAME), "scoreboard players set %s 0" % S("safe"), ["scoreboard players set %s 0" % S("hard")] if hasattr(N, "BIG") else [])
    fn("free", call("drop"), ["scoreboard players set %s %d" % (S(k), v) for k, v in (("act", 0), ("t", 0), ("kind", 0), ("chain", 0), ("open_b", 1), ("open_r", 1), ("frame", 0), ("wind", 0))], call("sip_allowed"), [call("shield_up")] if GUARDS else [])

    # a click: the game runs this the moment the click reaches the server, between two ticks
    dump(("enchantment", "fight", "click.json"), {
        "description": {"text": "Yours"}, "supported_items": "minecraft:iron_sword", "weight": 1, "max_level": 1, "anvil_cost": 1, "slots": ["mainhand"],
        "min_cost": {"base": 1, "per_level_above_first": 0}, "max_cost": {"base": 1, "per_level_above_first": 0},
        "effects": {"minecraft:post_piercing_attack": [{"effect": {"type": "minecraft:run_function", "function": NAME + ":fight/click"}}]}})
    fn("click", "execute if entity @s[gamemode=!adventure] run return 0", "scoreboard players add %s 1" % S("clicks"), "scoreboard players set #pressed cs 0", "execute at @s run " + call("point_at"),
       "execute if score #pressed cs matches 1 run return 0",
       "scoreboard players set %s 1" % S("want"), ["execute if predicate %s:fight/sprint run scoreboard players set %s 3" % (NAME, S("want"))] if hasattr(N, "BIG") else [], "scoreboard players set %s %d" % (S("want_t"), N.REMEMBERED + 1), "scoreboard players set #direct cs 1", call("intent"), "scoreboard players set #direct cs 0")
    spent = lambda more: fn("spent_" + more[0], "scoreboard players set %s 0" % S("want"), more[1], say("没力气了  out of breath", "gray"))
    fn("intent", "execute if score %s matches 1 if score %s matches 1 run return run %s" % (S("want"), S("open_b"), fn("begin_blow",
           "execute if score %s matches ..0 run return run %s" % (S("stam"), spent(("blow", []))),
           "execute if score %s matches 1 run return run %s" % (S("chain"), fn("begin_second", pick("blow", chain="second"))), pick("blow", chain="first"))),
       "execute if score %s matches 2 if score %s matches 1 run return run %s" % (S("want"), S("open_r"), fn("begin_roll",
           "execute if score %s matches ..0 run return run %s" % (S("stam"), spent(("roll", ["execute at @s run " + sound("block.dispenser.fail", 0.6, 0.8, "@s")]))),
           "scoreboard players operation %s = %s" % (S("went"), S("dir")), "execute if score %s matches 0 run scoreboard players operation %s = %s" % (S("went"), S("went"), S("want_d")),
           "scoreboard players add %s 1" % S("rolls"), "execute if score %s matches 0 run return run %s" % (S("went"), fn("begin_step_back", pick("roll", form="step_back"))), pick("roll", form="roll"))))
    if hasattr(N, "BIG"):
        fn("intent", "execute if score %s matches 3 if score %s matches 1 run return run %s" % (S("want"), S("open_b"), fn("begin_big", "execute if score %s matches ..0 run return run %s" % (S("stam"), call("spent_blow")),
            # forward held with it: the same blow, and the body goes with it
            "scoreboard players set %s 0" % S("ran"), ["execute if score %s matches %d run scoreboard players set %s 1" % (S("dir"), d, S("ran")) for d in (1, 5, 9)], call("start/big"))))
        fn("late_big", "scoreboard players operation #own cs = %s" % S("own"), "scoreboard players add %s %d" % (S("stam"), N.BLOW_COST["first"]), call("begin_big"), "scoreboard players operation %s = #own cs" % S("own"))

    # the keys
    keys = ("forward", "backward", "left", "right", "jump", "sneak")
    for k in keys:
        dump(("predicate", "fight", k + ".json"), {"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"type_specific": {"type": "minecraft:player", "input": {k: True}}}})
    dump(("predicate", "fight", "on_ground.json"), {"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"flags": {"is_on_ground": True}}})
    held = lambda k: "execute if predicate %s:fight/%s run " % (NAME, k)
    read_keys(keys, held)
    # one tick of one player
    fn("turn",
       ["scoreboard players add %s 0" % S(k) for k in PLAYER],
       "execute unless entity @s[tag=cs_met] run " + fn("met", "tag @s add cs_met", "scoreboard players set %s %d" % (S("stam"), N.STAMINA), ["scoreboard players set %s %d" % (S(k), N.CHOSEN.get(k, 0)) for k in CHOICES], ["scoreboard players set %s 99" % S(k) for k in ("rf_t", "rb_t", "rl_t", "rr_t", "any_t", "sneak_t")], call("settled"), call("free")),
       "execute unless entity @s[tag=cs_live] run return run " + fn("fallen", call("free"), "scoreboard players set %s %d" % (S("stam"), N.STAMINA), "scoreboard players set %s 0" % S("pend"), "scoreboard players set %s 0" % S("steady")),
       ["execute if score %s matches 1 run return run %s" % (S("mode"), call("plain"))] if "mode" in CHOICES else [],
       "execute unless items entity @s hotbar.0 *[minecraft:custom_data~{cs_sword:1b}] run " + call("outfit"),
       "scoreboard players remove @s[scores={cs_worn=1..}] cs_worn 1", "execute if score %s matches 1 run item replace entity @s saddle with minecraft:air" % S("worn"),
       "execute if score %s matches 1.. run scoreboard players remove %s 1" % (S("steady"), S("steady")),
       call("keys"),
       # both keys in one moment: the click is sent before the word that the other key went down, so a light blow that has hardly begun becomes the heavy one
       ["execute if score %s matches 1..2 if score %s matches ..%d if score #runkey cs matches 1 if score #runkey_was cs matches 0 run %s" % (S("chain"), S("t"), N.BIG["late"], call("late_big"))] if hasattr(N, "BIG") else [],
       "execute if score %s matches 1.. run %s" % (S("pend"), fn("pending", "execute if score %s matches 1 run return run %s" % (S("safe"), call("dodged")), "scoreboard players remove %s 1" % S("pend"),
           ["execute if score %s matches 0 if score %s matches %d run return run %s" % (S("pend"), S("pend_k"), i, call("wound/" + h)) for i, h in enumerate(HITS)])),
       "execute if score %s matches 1.. run %s" % (S("act"), call("advance")),
       "execute if score %s matches 1.. run %s" % (S("want"), call("intent")),
       # what begins in this tick has its first tick now, so a roll does not wait for the next one
       "execute if score %s matches 1.. if score %s matches 0 if score %s matches 0 run %s" % (S("act"), S("t"), S("hold"), call("advance")),
       "scoreboard players remove %s 1" % S("want_t"), "execute if score %s matches ..0 run scoreboard players set %s 0" % (S("want_t"), S("want")),
       "scoreboard players add %s 1" % S("idle"), "execute if score %s matches %d.. if score %s matches ..%d run scoreboard players add %s %d" % (S("idle"), N.STAMINA_WAIT, S("stam"), N.STAMINA - 1, S("stam"), N.STAMINA_BACK),
       # behind the shield it comes back slower
       ["execute if score %s matches 1.. if score %s matches %d.. if score %s matches ..%d run scoreboard players remove %s %d" % (S("guard"), S("idle"), N.STAMINA_WAIT, S("stam"), N.STAMINA - 1, S("stam"), N.STAMINA_BACK - N.GUARD_BACK),
        "execute if score %s matches 1.. run scoreboard players remove %s 1" % (S("guard"), S("guard"))] if GUARDS else [],
       "execute if score %s matches %d.. run scoreboard players set %s %d" % (S("stam"), N.STAMINA, S("stam"), N.STAMINA),
       call("bar"), look.hand(S), call("sips"),
       # the third style of roll: the jump key lifts the body by itself, but only while a roll would follow
       "scoreboard players set #lift cs 0", "execute if score %s matches 0 if score %s matches 2 if score %s matches 1 if score %s matches 1.. run scoreboard players set #lift cs 1" % (S("key"), S("style"), S("open_r"), S("stam")), held("jump") + "scoreboard players set #lift cs 0",
       "execute if score %s matches 0 unless score #lift cs = %s run %s" % (S("key"), S("lift"), fn("lift", "attribute @s minecraft:jump_strength base set 0", "execute if score #lift cs matches 1 run attribute @s minecraft:jump_strength base set %s" % f(N.LEAP_HOP))),
       "scoreboard players operation %s = #lift cs" % S("lift"),
       "scoreboard players remove %s 1" % S("say"), "execute if score %s matches ..0 run %s" % (S("say"), call("status")))
    # the bar: a full level is 1002 points at level 129, and the level's number goes when it is set back to 0, while the bar stays
    fn("bar", "execute if score %s = %s run return 0" % (S("stam"), S("bar")), "scoreboard players operation %s = %s" % (S("bar"), S("stam")), "xp set @s 129 levels",
       "scoreboard players operation #bar cs = %s" % S("stam"), "scoreboard players operation #bar cs *= #1000 cs", "scoreboard players set #full cs %d" % N.STAMINA, "scoreboard players operation #bar cs /= #full cs",
       fn("bar_set", *["execute if score #bar cs matches %d..%d run xp set @s %d points" % (i * 20, i * 20 + 19, i * 20) for i in range(51)]), "xp set @s 0 levels")

    # what the post does to you
    fn("dodged", "scoreboard players set %s 0" % S("pend"), "scoreboard players add %s 1" % S("dodged"), "execute at @s run " + sound("block.amethyst_block.chime", 1.6, 1.3), "execute at @s run " + sound("entity.player.attack.nodamage", 1, 0.7),
       "execute at @s run particle minecraft:end_rod ~ ~0.9 ~ 0.4 0.4 0.4 0.06 10", say("闪过  dodged", "aqua"))
    for i, (name, h) in enumerate(HITS.items()):
        fn("struck/" + name, "tag @s add cs_swept", "execute if score %s matches 1 run return run %s" % (S("safe"), call("dodged")),
           "execute if score %s matches 1 run return run %s" % (S("far"), fn("held/" + name, "scoreboard players set %s %d" % (S("pend"), N.FORGIVEN), "scoreboard players set %s %d" % (S("pend_k"), i))),
           call("wound/" + name))
        fn("wound/" + name, "scoreboard players add %s 1" % S("wounds"), "scoreboard players set %s 0" % S("pend"), "scoreboard players operation #cut cs = %s" % S("wind"),
           "execute at @e[type=minecraft:marker,tag=cs_post,limit=1] run damage @s %s %s:beam at ~ ~ ~" % (f(h["damage"]), NAME),
           "execute at @s run " + sound("entity.player.attack.crit", 1, 0.7), "execute at @s run " + sound("block.wood.break", 1.4, 0.6), "execute at @s run particle minecraft:crit ~ ~1 ~ 0.3 0.4 0.3 0.5 20",
           "execute store result score #hp cs run data get entity @s Health 10", "execute if score #hp cs matches ..0 run return 0",
           "execute if score %s matches ..0 run %s" % (S("steady"), call("start/" + h["reaction"])),
           "execute if score #cut cs matches 1 run " + fn("cut_off", "scoreboard players add #cut_off cs 1", say("你的招被打断  struck out of your blow", "red")),
           impulse(h["push"]), "execute at @e[type=minecraft:marker,tag=cs_post,limit=1] facing entity @s feet rotated ~%s 0 run %s" % (f(h["along"]), call("throw")))
    for name in ("blow", "beam"):
        dump(("damage_type", name + ".json"), {"message_id": "generic" if name == "beam" else "player", "exhaustion": 0, "scaling": "never"})


def write():
    throw()
    player()
