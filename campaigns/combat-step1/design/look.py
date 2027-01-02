"""What the player sees of their own blow: the sword's place in the hand, tick by tick, and the arc drawn where the blade can touch.

The sword is one item whose model the game picks by a number on the stack (`cs_frame`); each number is the same picture held another way. A pose here is said for
the eye: where the grip is (right, up, toward you), which way the blade points and which way its flat faces. The arm's own swing, which the client draws by itself
from the click on, is laid over it."""
import json
import math
import os
import struct
import zlib

import combat_numbers as N
from moves import ACTIONS, WEIGHTS, last
from out import NAME, ROOT, call, f, fn

ARM = (0.56, -0.52, -0.72)
SCALE = 0.68


def norm(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def display(grip, blade, flat):
    """The model's `display` block that puts the grip there with the blade that way: the picture's blade runs up its diagonal, its flat is its face."""
    b = norm(blade)
    n = [flat[i] - b[i] * sum(x * y for x, y in zip(flat, b)) for i in range(3)]
    n = norm(n)
    v = cross(n, b)
    h = math.sqrt(0.5)
    cols = [tuple(h * (b[i] - v[i]) for i in range(3)), tuple(h * (b[i] + v[i]) for i in range(3)), n]   # where the picture's x, y and z go
    m = lambda r, c: cols[c][r]
    y = math.asin(max(-1, min(1, m(0, 2))))
    x, z = math.atan2(-m(1, 2), m(2, 2)), math.atan2(-m(0, 1), m(0, 0))
    hilt = [SCALE * -0.344 * (cols[0][i] + cols[1][i]) for i in range(3)]
    return {"rotation": [round(math.degrees(a), 2) for a in (x, y, z)], "translation": [round(16 * (grip[i] - ARM[i] - hilt[i]), 3) for i in range(3)], "scale": [SCALE] * 3}


# grip, blade, flat; the eye is at 0, 0, 0 and looks along -z
REST = ((0.60, -0.55, -0.72), (-0.05, 0.94, -0.30), (-1, 0, 0))
POSES = {
    "first": {"raised": ((0.50, -0.27, -0.76), (0.34, 0.90, -0.05), (-0.75, 0.3, 0.6)),     # up over the right shoulder
              "falling": ((0.36, -0.28, -0.86), (0.45, 0.30, -0.85), (-0.35, 0.9, 0.1)),
              "across": ((-0.02, -0.38, -0.92), (-0.45, 0.02, -0.90), (-0.15, 1, 0)),
              "done": ((-0.36, -0.46, -0.78), (-0.95, -0.12, -0.35), (-0.1, 1, 0))},         # out to the left
    "second": {"raised": ((-0.30, -0.30, -0.70), (-0.72, 0.66, 0.05), (0.5, 0.6, 0.6)),     # back over the left shoulder
               "falling": ((-0.14, -0.32, -0.88), (-0.62, 0.20, -0.80), (0.3, 0.95, 0.1)),
               "across": ((0.22, -0.40, -0.92), (0.30, 0.02, -0.95), (0.15, 1, 0)),
               "done": ((0.62, -0.48, -0.80), (0.97, -0.08, -0.40), (0.1, 1, 0))},            # out to the right
    "big": {"raised": ((0.34, -0.06, -0.72), (0.22, 0.80, 0.55), (-1, 0.1, 0.2)),           # high over the head, the point behind it
            "falling": ((0.28, -0.14, -0.86), (0.10, 0.62, -0.78), (-1, 0.1, 0)),
            "across": ((0.10, -0.36, -0.98), (-0.08, -0.12, -1.0), (-1, 0.1, 0)),
            "done": ((-0.04, -0.66, -0.86), (-0.28, -0.62, -0.72), (-1, 0.2, 0.2))},        # down in the ground before you
}
TUCK = ((0.42, -0.62, -0.60), (-0.85, 0.45, -0.1), (0, 0.3, 1))
REEL = ((0.66, -0.72, -0.70), (0.55, 0.45, -0.60), (-1, 0, 0.3))
SEEN = 2       # ticks from the server's picture to the client's, over the swing the client began on its own at the click
FRAMES = []    # every picture of the sword, by number


def between(a, b, u):
    return tuple(tuple(x + (y - x) * u for x, y in zip(p, q)) for p, q in zip(a, b))


def frame(pose):
    d = display(*pose)
    if d not in FRAMES:
        FRAMES.append(d)
    return FRAMES.index(d)


def swing_length(a):
    """How long the client draws the arm's swing for: twice the time to where the next blow may begin, since a click starts the swing anew only past its middle."""
    return 2 * next(c["from"] for c in a["cancels"] if c["into"] == "blow")


def swung(a):
    """How long the arm's swing that the client began is: it is the light blow's, whatever the blow turns out to be, since the client swings before anybody is asked."""
    return swing_length(a if a["chain"] != "big" else next(x for x in ACTIONS.values() if x.get("chain") == "first"))


def turned(axis, degrees, v):
    """The vector turned about an axis of the eye, as the game turns it."""
    c, s = math.cos(math.radians(degrees)), math.sin(math.radians(degrees))
    x, y, z = v
    return {"x": (x, y * c - z * s, y * s + z * c), "y": (x * c + z * s, y, z * c - x * s), "z": (x * c - y * s, x * s + y * c, z)}[axis]


def under_swing(pose, share):
    """The pose that, under the client's own swing at this share of its length, comes out as `pose`."""
    share = max(0.0, min(1.0, share))
    s, slow = math.sin(math.sqrt(share) * math.pi), math.sin(share * share * math.pi)
    moved = (-0.4 * s, 0.2 * math.sin(math.sqrt(share) * 2 * math.pi), -0.2 * math.sin(share * math.pi))

    def undo(v):
        for axis, degrees in (("y", 45 - 20 * slow), ("z", -20 * s), ("x", -80 * s), ("y", -45)):   # the game's order, undone from the outside in
            v = turned(axis, -degrees, v)
        return v
    grip = undo(tuple(pose[0][i] - ARM[i] - moved[i] for i in range(3)))
    return tuple(g + o for g, o in zip(grip, ARM)), undo(pose[1]), undo(pose[2])


def track(a, own=False):
    """[(tick, number of the picture)] of an action, only where it changes. `own`: the client is drawing its own swing meanwhile, begun at the click."""
    out = []
    end = last(a)
    for t in range(0, end + 1):
        if a["kind"] == "reaction":
            pose = REEL
        elif a["kind"] == "roll":
            pose = between(REST, TUCK, min(1, (t + 1) / 2)) if t < end - 2 else REST
        else:
            p, S, over = POSES[a["chain"]], a["startup"], a["startup"] + 3
            if t < S:
                u = (t + 1) / S
                start = REST if a["chain"] != "second" else between(REST, POSES["first"]["done"], 0.6)
                pose = between(start, p["raised"], min(1, 1.5 * u))
            elif t < over:
                pose = (p["falling"], p["across"], p["done"])[t - S]
            elif t <= over + 2:
                pose = between(p["done"], REST, 0.03 * (t - over))
            else:
                pose = None
            if own and pose:
                pose = under_swing(pose, (t + SEEN) / swung(a))
            if pose is None:
                held = under_swing(p["done"], (over + 2 + SEEN) / swung(a)) if own else p["done"]
                u = (t - over - 2) / max(1, end - over - 2)
                pose = between(held, REST, u * u * (3 - 2 * u))
        k = frame(pose)
        if not out or out[-1][1] != k:
            out.append((t, k))
    return out


frame(REST)


def arc(a):
    """The cut is shown as a crescent as wide and as far as the blade touches, for three ticks."""
    s = a["shape"]
    lean = math.radians(s["slant"] if s["from"] == "right" else -s["slant"])
    turn = [0, 0, math.sin(lean / 2), math.cos(lean / 2)]
    size = 2 * s["reach"]
    return fn("arc/" + a["name"], "execute positioned ~ ~%s ~ run summon minecraft:item_display ~ ~ ~ {Tags:[\"cs_arc\",\"cs_new\"],item:{id:\"minecraft:paper\",count:1,components:{\"minecraft:item_model\":\"%s:arc_%s_0\"}},item_display:\"none\",brightness:{sky:15,block:15},"
              "transformation:{translation:[0f,0f,0f],left_rotation:[%s],scale:[%sf,%sf,%sf],right_rotation:[0f,0f,0f,1f]}}" % (f(s["high"]), NAME, s.get("picture", s["from"]), ",".join(f(c) + "f" for c in turn), f(size), f(size), f(size)),
              "rotate @e[type=minecraft:item_display,tag=cs_new,limit=1] ~ ~", "scoreboard players set @e[type=minecraft:item_display,tag=cs_new] cs 0", "tag @e[tag=cs_new] remove cs_new")


def arcs():
    """Each tick: a drawn arc goes through its pictures and is gone."""
    me = "@e[type=minecraft:item_display,tag=cs_arc%s]"
    return fn("arcs", "scoreboard players add %s cs 1" % (me % ""),
              ["execute as %s if items entity @s contents *[minecraft:item_model=\"%s:arc_%s_%d\"] run data modify entity @s item.components.\"minecraft:item_model\" set value \"%s:arc_%s_%d\"" % (
                  me % ",scores={cs=%d}" % (i + 1), NAME, side, i, NAME, side, i + 1) for side in ARCS for i in range(3)], "kill " + me % ",scores={cs=5..}")


MODES = []
ARCS = ("right", "left") + (("big",) if hasattr(N, "BIG") else ())


def hand(S):
    """The stack in the first slot is given the number of its picture, and what the client does by itself on a click: the swing's length and its first sound."""
    for way in map(str.lower, N.BLOWS):
        for weight in WEIGHTS:
            MODES.append({"swing": swing_length(ACTIONS["blow_first_%s_%s" % (way, weight)]), "type": "whack", "sound": "minecraft:entity.player.attack.nodamage" if way != "b" else None})
    n = len(MODES)
    MODES.append({"swing": 6, "type": "none", "sound": "minecraft:block.dispenser.fail"})     # nothing left to strike with
    MODES.append({"swing": 6, "type": "none", "sound": None})                                 # beside yourself
    MODES.append({"swing": 1, "type": "whack", "sound": None})                                # a blow the client did not begin with a swing of its own: the pictures alone carry it
    return fn("hand",
              "scoreboard players operation #mode cs = %s" % S("blow"), "scoreboard players operation #mode cs += #mode cs", "scoreboard players operation #mode cs += %s" % S("weight"),
              "execute if score %s matches 0 if score %s matches ..0 run scoreboard players set #mode cs %d" % (S("act"), S("stam"), n), "execute if score %s matches 3 run scoreboard players set #mode cs %d" % (S("kind"), n + 1),
              "execute if score %s matches 1 if score %s matches 0 run scoreboard players set #mode cs %d" % (S("kind"), S("own"), n + 2),
              "execute unless score #mode cs = %s run %s" % (S("mode_shown"), fn("hand_mode", "scoreboard players operation %s = #mode cs" % S("mode_shown"),
                  ["execute if score #mode cs matches %d run item modify entity @s hotbar.0 {\"function\":\"minecraft:set_components\",\"components\":{%s}}" % (i, components(m)) for i, m in enumerate(MODES)])),
              "execute unless score %s = %s run %s" % (S("frame"), S("frame_shown"), fn("hand_frame", "scoreboard players operation %s = %s" % (S("frame_shown"), S("frame")),
                  "item modify entity @s hotbar.0 {\"function\":\"minecraft:set_custom_model_data\",\"floats\":{\"mode\":\"replace_all\",\"values\":[{\"type\":\"minecraft:score\",\"target\":\"this\",\"score\":\"cs_frame\"}]},"
                  "\"flags\":{\"mode\":\"replace_all\",\"values\":[%s]}}" % ("true" if N.KEY_CUE else "false"))))


def components(m):
    sound = ',"sound":"%s"' % m["sound"] if m["sound"] else ""
    return '"minecraft:swing_animation":{"type":"%s","duration":%d},"minecraft:piercing_weapon":{"deals_knockback":false%s}' % (m["type"], m["swing"], sound)


# ---------------------------------------------------------------- the resource pack

def png(wide, high, colour):
    rows = b"".join(b"\0" + b"".join(bytes(colour(x, y)) for x in range(wide)) for y in range(high))
    chunk = lambda kind, data: struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", wide, high, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b"")


def crescent(step, side, size=64):
    """Seen from above, ahead is up. The cut runs from its first side to the other: in the first picture it is half way, then whole, then it fades from its beginning."""
    half = (N.BIG["wide"] if side == "big" else N.BLOW_WIDE) / 2

    def colour(px, py):
        x, y = (px + 0.5) / size * 2 - 1, 1 - (py + 0.5) / size * 2
        r, a = math.hypot(x, y), math.degrees(math.atan2(x, y))
        u = ((half + a) if side == "left" else (half - a)) / (2 * half)   # 0 where the cut begins, 1 where it ends
        if not 0 <= u <= 1:
            return 0, 0, 0, 0
        inner = 1 - 0.55 * math.sin(math.pi * u) - 0.08
        if not inner <= r <= 1:
            return 0, 0, 0, 0
        edge = (r - inner) / (1 - inner)
        head = (0.62, 1, 1, 1)[step]
        tail = (0.0, 0.0, 0.35, 0.7)[step]
        if not tail <= u <= head:
            return 0, 0, 0, 0
        body = (u - tail) / max(0.01, head - tail)
        v = edge ** 1.1 * (0.35 + 0.65 * body) * (1, 1, 0.7, 0.4)[step]
        return (255, 226, 150, int(250 * min(1, 1.25 * v))) if side == "big" else (235, 245, 255, int(235 * v))
    return png(size, size, colour)


def pack():
    """Everything the hand and the arc need of the client, written beside the campaign; `lay_over.py` puts it into the built resource pack."""
    top = os.path.join(ROOT, "pack", "assets", NAME)

    def put(path, data):
        path = os.path.join(top, *path.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as h:
            h.write(data if isinstance(data, bytes) else (json.dumps(data, indent=1) + "\n").encode())
    tuck = frame(between(REST, TUCK, 0.6))
    for i, held in enumerate(FRAMES):
        put("models/item/blade_%d.json" % i, {"parent": "minecraft:item/handheld", "textures": {"layer0": "minecraft:item/iron_sword"}, "display": {"firstperson_righthand": held}})
    model = lambda i: {"type": "minecraft:model", "model": "%s:item/blade_%d" % (NAME, i)}
    rest = {"type": "minecraft:condition", "property": "minecraft:custom_model_data", "index": 0, "on_false": model(0),
            "on_true": {"type": "minecraft:condition", "property": "minecraft:keybind_down", "keybind": "key.jump", "on_true": model(tuck), "on_false": model(0)}}
    put("items/blade.json", {"hand_animation_on_swap": False, "model": {"type": "minecraft:range_dispatch", "property": "minecraft:custom_model_data", "index": 0, "fallback": rest,
                                                                       "entries": [{"threshold": i, "model": model(i)} for i in range(1, len(FRAMES))]}})
    for side in ARCS:
        for step in range(4):
            name = "arc_%s_%d" % (side, step)
            put("textures/item/%s.png" % name, crescent(step, side))
            # a flat square in the middle of the cell, lying level; the game turns what such a body shows half round, so the picture's top is at the back
            put("models/item/%s.json" % name, {"textures": {"a": "%s:item/%s" % (NAME, name), "particle": "#a"}, "elements": [{"from": [0, 8, 0], "to": [16, 8, 16], "shade": False, "faces": {
                "up": {"texture": "#a", "uv": [0, 0, 16, 16]}, "down": {"texture": "#a", "uv": [0, 16, 16, 0]}}}]})
            put("items/%s.json" % name, {"model": {"type": "minecraft:model", "model": "%s:item/%s" % (NAME, name)}})
