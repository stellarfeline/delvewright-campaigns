"""The slice's assembly rigs: a hung lamp and six rolling casks.

A rig is parts and keyframes (engine `docs/reference/compiler.md`, the rig
library). Its origin is the mark cell's centre at its floor plane; `+z` is its
front, and every rig here faces south, down the street, so rig axes are world
axes. Numbers are rounded to six decimals; no clock, no random source.
"""
import json, math, os
from ground import PREFABS, NAME
import stage

ID = [0.0, 0.0, 0.0, 1.0]
SPDX = "GPL-3.0-or-later"


def r6(v):
    return round(v, 6) + 0.0


def rot(q, v):
    x, y, z, w = q
    tx, ty, tz = 2 * (y * v[2] - z * v[1]), 2 * (z * v[0] - x * v[2]), 2 * (x * v[1] - y * v[0])
    return (v[0] + w * tx + y * tz - z * ty, v[1] + w * ty + z * tx - x * tz,
            v[2] + w * tz + x * ty - y * tx)


def part(centre, scale, q=ID):
    """A block of `scale` turned by `q` about its own `centre`."""
    half = rot(q, [s / 2 for s in scale])
    return {"translation": [r6(c - h) for c, h in zip(centre, half)],
            "left_rotation": [r6(v) for v in q], "scale": [r6(s) for s in scale],
            "right_rotation": ID}


def save(name, parts, clips):
    d = os.path.join(PREFABS, "rigs", name)
    os.makedirs(d, exist_ok=True)
    doc = {"rig_version": 1, "parts": parts, "clips": clips,
           "provenance": {"generator": f"campaigns/{NAME}/design/generator/rigs.py",
                          "source": "original", "spdx": SPDX}}
    with open(os.path.join(d, "rig.json"), "w") as f:
        json.dump(doc, f, separators=(",", ":"), sort_keys=True)
        f.write("\n")


GONE = 0.001


def lamp():
    """A festival lamp the size of a man, on a rope from the beam seven up."""
    size, hang, beam = 2.6, 3.0, 7.0
    parts = [{"id": "lamp", "kind": "block", "block": "minecraft:lantern[hanging=false]"},
             {"id": "rope", "kind": "block", "block": "minecraft:iron_chain[axis=y]"},
             {"id": "heart", "kind": "block", "block": "minecraft:shroomlight"}]

    def frame(bottom, tilt, roped=True, scale=1.0):
        q = [0.0, 0.0, math.sin(tilt / 2), math.cos(tilt / 2)]
        # swings about the beam
        def swing(y):
            v = rot(q, (0.0, y - beam, 0.0))
            return (v[0], v[1] + beam, v[2])
        top = bottom + size * 9 / 16
        rope = max(GONE, beam - top) if roped else GONE
        s = size * scale
        return [part(swing(bottom + s / 2), [s, s, s], q),
                part(swing(top + rope / 2), [1.0 if roped else GONE, rope, 1.0 if roped else GONE], q),
                part(swing(bottom + s * 3.5 / 16), [s * 0.3, s * 0.36, s * 0.3], q)]

    hangs = [frame(hang, 0.05 * math.sin(2 * math.pi * i / 16)) for i in range(16)]
    drop = []
    for t in range(9):
        drop.append(frame(max(0.0, hang - 0.05 * t * t), 0.0, roped=False))
    drop += [frame(0.0, 0.0, roped=False)] * 2
    drop.append(frame(0.0, 0.0, roped=False, scale=GONE))
    save(f"{NAME}-lamp", parts, {
        "hang": {"ticks_per_frame": 4, "loop": True, "frames": hangs},
        "fall": {"ticks_per_frame": 1, "loop": False, "frames": drop},
        "gone": {"ticks_per_frame": 1, "loop": False,
                 "frames": [frame(0.0, 0.0, roped=False, scale=GONE)]}})
    return len(drop)


def casks():
    """A long cask: three barrels end to end, a block and a half through."""
    d = 2 * stage.RADIUS
    parts = [{"id": f"stave-{i}", "kind": "block", "block": f"minecraft:barrel[facing={f},open=false]"}
             for i, f in enumerate(("west", "west", "east"))]
    for n, c in stage.CASKS.items():
        x0, y0, z0 = c["at"][0] + 0.5, stage.walk(c["at"][1]), c["at"][1] + 0.5

        def frame(p, turn, scale=1.0):
            q = [math.sin(turn / 2), 0.0, 0.0, math.cos(turn / 2)]
            return [part((p[0] - x0 + (i - 1), p[1] - y0, p[2] - z0),
                         [1.0 * scale, d * scale, d * scale], q) for i in range(3)]

        path = stage.roll(n)
        turn, last, frames = 0.0, path[0], []
        for p in path:
            turn += (p[2] - last[2]) / stage.RADIUS
            last = p
            frames.append(frame(p, turn))
        frames.append(frame(last, turn, GONE))
        save(f"{NAME}-cask-{n}", parts, {
            "rest": {"ticks_per_frame": 20, "loop": True, "frames": [frame(path[0], 0.0)] * 2},
            "roll": {"ticks_per_frame": 1, "loop": False, "frames": frames},
            "gone": {"ticks_per_frame": 1, "loop": False, "frames": [frame(path[0], 0.0, GONE)]}})


if __name__ == "__main__":
    lamp()
    casks()
    for n in stage.CASKS:
        print(n, len(stage.roll(n)), "ticks;", stage.hits(n))
