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
from moves import ACTIONS, last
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


def between(a, b, u):
    return tuple(tuple(x + (y - x) * u for x, y in zip(p, q)) for p, q in zip(a, b))


def along(keys, n):
    """`n` poses evenly along keys [(share of the way, pose)]."""
    out = []
    for i in range(n):
        u = i / (n - 1)
        for (u0, a), (u1, b) in zip(keys, keys[1:]):
            if u0 <= u <= u1:
                out.append(between(a, b, (u - u0) / (u1 - u0)))
                break
    return out


P = {
    "raised": ((0.62, -0.28, -0.62), (0.75, 0.62, 0.35), (-0.3, 0.6, 0.5)),       # back over the right shoulder
    "mid": ((0.30, -0.36, -0.95), (0.25, 0.10, -1.0), (0, 1, 0.1)),
    "swept": ((-0.25, -0.50, -0.80), (-1.0, -0.15, -0.45), (0, 1, 0)),             # out to the left
    "left": ((-0.30, -0.32, -0.66), (-0.85, 0.55, 0.15), (0.2, 0.7, 0.4)),         # back over the left shoulder
    "returned": ((0.70, -0.52, -0.80), (1.0, -0.15, -0.45), (0, 1, 0)),            # out to the right
    "tuck": ((0.42, -0.62, -0.60), (-0.85, 0.45, -0.1), (0, 0.3, 1)),
    "reel": ((0.66, -0.72, -0.70), (0.55, 0.45, -0.60), (-1, 0, 0.3)),
}
RAISE, CUT, BACK = 6, 4, 8
FRAMES = [REST]
SETS = {}


def frames(name, poses):
    SETS[name] = (len(FRAMES), len(poses))
    FRAMES.extend(poses)


frames("first_raise", along([(0, between(REST, P["raised"], 0.45)), (0.7, P["raised"]), (1, P["raised"])], RAISE))
frames("first_cut", along([(0, P["mid"]), (1, P["swept"])], CUT))
frames("first_back", along([(0, P["swept"]), (0.35, P["swept"]), (1, REST)], BACK))
frames("second_raise", along([(0, between(P["swept"], P["left"], 0.5)), (0.6, P["left"]), (1, P["left"])], RAISE))
frames("second_cut", along([(0, between(P["mid"], P["swept"], 0.3)), (1, P["returned"])], CUT))
frames("second_back", along([(0, P["returned"]), (0.35, P["returned"]), (1, REST)], BACK))
frames("tuck", [between(REST, P["tuck"], 0.6), P["tuck"]])
frames("reel", [P["reel"]])


def one(name, share):
    first, n = SETS[name]
    return first + min(n - 1, max(0, round(share * (n - 1))))


def track(a):
    """[(tick, frame)] of an action, only where the frame changes."""
    out = []
    for t in range(0, last(a) + 1):
        if a["kind"] == "reaction":
            k = one("reel", 0)
        elif a["kind"] == "roll":
            k = one("tuck", t / 2) if t < last(a) - 2 else 0
        elif t < a["startup"]:
            k = one(a["chain"] + "_raise", t / max(1, a["startup"] - 1))
        elif t < a["startup"] + 3:
            k = one(a["chain"] + "_cut", (t - a["startup"] + 1) / 3)
        else:
            b = a["startup"] + 3
            k = one(a["chain"] + "_back", (t - b) / max(1, last(a) - b))
        if not out or out[-1][1] != k:
            out.append((t, k))
    return out


def arc(a):
    """The cut is shown as a crescent as wide and as far as the blade touches, for three ticks."""
    s = a["shape"]
    lean = math.radians(s["slant"] if s["from"] == "right" else -s["slant"])
    turn = [0, 0, math.sin(lean / 2), math.cos(lean / 2)]
    size = 2 * s["reach"]
    return fn("arc/" + a["name"], "execute positioned ~ ~%s ~ run summon minecraft:item_display ~ ~ ~ {Tags:[\"cs_arc\",\"cs_new\"],item:{id:\"minecraft:paper\",count:1,components:{\"minecraft:item_model\":\"%s:arc_%s_0\"}},item_display:\"none\",brightness:{sky:15,block:15},"
              "transformation:{translation:[0f,0f,0f],left_rotation:[%s],scale:[%sf,%sf,%sf],right_rotation:[0f,0f,0f,1f]}}" % (f(s["high"]), NAME, s["from"], ",".join(f(c) + "f" for c in turn), f(size), f(size), f(size)),
              "rotate @e[type=minecraft:item_display,tag=cs_new,limit=1] ~ ~", "scoreboard players set @e[type=minecraft:item_display,tag=cs_new] cs 0", "tag @e[tag=cs_new] remove cs_new")


def arcs():
    """Each tick: a drawn arc goes through its pictures and is gone."""
    me = "@e[type=minecraft:item_display,tag=cs_arc%s]"
    return fn("arcs", "scoreboard players add %s cs 1" % (me % ""),
              ["execute as %s if items entity @s contents *[minecraft:item_model=\"%s:arc_%s_%d\"] run data modify entity @s item.components.\"minecraft:item_model\" set value \"%s:arc_%s_%d\"" % (
                  me % ",scores={cs=%d}" % (i + 1), NAME, side, i, NAME, side, i + 1) for side in ("right", "left") for i in range(3)], "kill " + me % ",scores={cs=5..}")


MODES = []


def hand(S):
    """The stack in the first slot is given the number of its picture, and what the client does by itself on a click: the swing's length and its first sound."""
    for w, way in enumerate("ABC"):
        for weight in (N.HEAVY, N.LIGHT):
            MODES.append({"swing": N.SWING_SHOWN[way][weight], "type": "whack", "sound": "minecraft:entity.player.attack.nodamage" if way != "B" else None})
    MODES.append({"swing": 6, "type": "none", "sound": "minecraft:block.dispenser.fail"})     # nothing left to strike with
    MODES.append({"swing": 6, "type": "none", "sound": None})                                 # beside yourself
    return fn("hand",
              "scoreboard players operation #mode cs = %s" % S("blow"), "scoreboard players operation #mode cs += #mode cs", "scoreboard players operation #mode cs += %s" % S("weight"),
              "execute if score %s matches 0 if score %s matches ..0 run scoreboard players set #mode cs 6" % (S("act"), S("stam")), "execute if score %s matches 3 run scoreboard players set #mode cs 7" % S("kind"),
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
    half = N.BLOW_WIDE / 2

    def colour(px, py):
        x, y = (px + 0.5) / size * 2 - 1, 1 - (py + 0.5) / size * 2
        r, a = math.hypot(x, y), math.degrees(math.atan2(x, y))
        u = ((half - a) if side == "right" else (half + a)) / (2 * half)   # 0 where the cut begins, 1 where it ends
        if not 0 <= u <= 1:
            return 0, 0, 0, 0
        inner = 1 - 0.42 * math.sin(math.pi * u) - 0.06
        if not inner <= r <= 1:
            return 0, 0, 0, 0
        edge = (r - inner) / (1 - inner)
        head = (0.62, 1, 1, 1)[step]
        tail = (0.0, 0.0, 0.35, 0.7)[step]
        if not tail <= u <= head:
            return 0, 0, 0, 0
        body = (u - tail) / max(0.01, head - tail)
        v = edge ** 1.6 * (0.25 + 0.75 * body) * (1, 1, 0.7, 0.4)[step]
        return 235, 245, 255, int(235 * v)
    return png(size, size, colour)


def pack():
    """Everything the hand and the arc need of the client, written beside the campaign; `lay_over.py` puts it into the built resource pack."""
    top = os.path.join(ROOT, "pack", "assets", NAME)

    def put(path, data):
        path = os.path.join(top, *path.split("/"))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as h:
            h.write(data if isinstance(data, bytes) else (json.dumps(data, indent=1) + "\n").encode())
    for i, pose in enumerate(FRAMES):
        put("models/item/blade_%d.json" % i, {"parent": "minecraft:item/handheld", "textures": {"layer0": "minecraft:item/iron_sword"}, "display": {"firstperson_righthand": display(*pose)}})
    model = lambda i: {"type": "minecraft:model", "model": "%s:item/blade_%d" % (NAME, i)}
    rest = {"type": "minecraft:condition", "property": "minecraft:custom_model_data", "index": 0, "on_false": model(0),
            "on_true": {"type": "minecraft:condition", "property": "minecraft:keybind_down", "keybind": "key.jump", "on_true": model(SETS["tuck"][0]), "on_false": model(0)}}
    put("items/blade.json", {"hand_animation_on_swap": False, "model": {"type": "minecraft:range_dispatch", "property": "minecraft:custom_model_data", "index": 0, "fallback": rest,
                                                                       "entries": [{"threshold": i, "model": model(i)} for i in range(1, len(FRAMES))]}})
    for side in ("right", "left"):
        for step in range(4):
            name = "arc_%s_%d" % (side, step)
            put("textures/item/%s.png" % name, crescent(step, side))
            # a flat square in the middle of the cell, lying on the ground's plane, its picture's top ahead
            put("models/item/%s.json" % name, {"textures": {"a": "%s:item/%s" % (NAME, name), "particle": "#a"}, "elements": [{"from": [0, 8, 0], "to": [16, 8, 16], "shade": False, "faces": {
                "up": {"texture": "#a", "uv": [16, 16, 0, 0]}, "down": {"texture": "#a", "uv": [16, 0, 0, 16]}}}]})
            put("items/%s.json" % name, {"model": {"type": "minecraft:model", "model": "%s:item/%s" % (NAME, name)}})
