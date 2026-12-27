"""The Guest of Honour's body, as parts: an angler from the deep in a napkin, with a fork and a knife.

One builder, two uses: `hometide-angler`, the rig of what stands and lies in the harbour, as high as a house; and `WALKER`,
the smaller one that comes ashore, whose parts `guest.py` makes and moves by its own functions. `+z` is its front, the
origin the middle of its foot. No random source: a colour is a hash of the voxel."""
import json, math, os
from cells import h
from dsl import NAME, PREFABS
from rigs import GONE, ID, mul, pose, rot, turn

C, R = (0.0, 8.6, -5.0), (7.2, 7.0, 9.4)
HINGE = (0.0, 7.0, -3.0)
BACK = ("dark_prismarine", "dark_prismarine", "prismarine_bricks", "cyan_terracotta")
SIDE = ("cyan_terracotta", "prismarine_bricks", "dark_prismarine", "light_blue_terracotta")
BELLY = ("light_gray_terracotta", "white_terracotta", "light_blue_terracotta")
SPINE, TOOTH, IRON = "dark_prismarine", "bone_block[axis=y]", "iron_block"
qx, qy, qz = (lambda a: turn(0, a)), (lambda a: turn(1, a)), (lambda a: turn(2, a))


class Move:
    """Turn about a pivot, then shift."""

    def __init__(self, shift=(0, 0, 0), q=ID, pivot=(0, 0, 0)):
        self.shift, self.q, self.pivot = shift, q, pivot

    def __call__(self, c, q):
        v = rot(self.q, [a - p for a, p in zip(c, self.pivot)])
        return [a + p + s for a, p, s in zip(v, self.pivot, self.shift)], mul(self.q, q)


def inside(p):
    return sum(((a - c) / r) ** 2 for a, c, r in zip(p, C, R)) <= 1.0


def body(v):
    """`[(group, block, centre, size, turn)]`, its skin in voxels of `v`."""
    out = []

    def add(group, block, c, s, q=ID):
        out.append((group, block, tuple(c), tuple(s) if hasattr(s, "__len__") else (s,) * 3, q))

    n = math.ceil(10 / v)
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            for k in range(-n, n + 1):
                p = (C[0] + i * v, C[1] + j * v, C[2] + k * v)
                if not inside(p) or all(inside([p[a] + (d if a == b else 0) for a in range(3)]) for b in range(3) for d in (v, -v)):
                    continue
                front = p[2] > HINGE[2]
                skin = BACK if p[1] > 11.5 else SIDE if p[1] > 5.5 else BELLY
                add(("upper" if p[1] > HINGE[1] else "jaw") if front else "body", skin[int(h(951, i, j, k) * len(skin))], p, v)
    add("body", "black_concrete", (0, 7.6, -5.4), (12.0, 10.5, 1.2))
    add("jaw", "crimson_hyphae[axis=y]", (0, 4.0, -0.6), (4.2, 0.9, 6.0))
    for s, lo, count in ((1, "upper", 11), (-1, "jaw", 10)):
        for t in range(count):
            a = math.radians(-68 + 136 * t / (count - 1))
            size = 1.5 + 1.3 * h(952, s, t)
            add(lo, TOOTH, (7.0 * math.sin(a), HINGE[1] + (0.7 if s == 1 else 0.1) - s * size / 2, C[2] + 9.5 * math.cos(a)),
                (0.5, size, 0.5), qy(a + math.pi / 4))
    for s in (-1, 1):
        add("eye", "white_concrete", (4.1 * s, 12.9, 2.2), 3.7, qy(0.3 * s))
        add("pupil", "black_concrete", (4.62 * s, 12.9, 3.9), (1.7, 1.7, 0.6), qy(0.3 * s))
        add("lid", SPINE, (4.1 * s, 15.0, 2.3), (4.1, 0.9, 4.1), qy(0.3 * s))
        for t in range(4):  # its fins, held out like hands
            add("fin", SPINE, (s * (6.6 + 0.55 * t), 3.6 - 0.35 * t, 2.2 + 0.2 * t), (0.7, 0.6, 5.6 - 0.8 * t), mul(qy(s * (0.12 * t - 0.1)), qx(0.35)))
        add("fin", "prismarine_bricks", (s * 7.2, 4.6, -1.0), (2.2, 2.2, 3.0), qx(0.4))
    for t in range(12):  # the rod and its lamp
        a = math.pi * t / 11
        add("lure", SPINE, (0, 15.6 + 3.4 * math.sin(a), 1.2 - 5.4 * math.cos(a)), 0.55)
    add("lure", SPINE, (0, 15.9, 6.6), (0.35, 1.4, 0.35))
    add("lure", "sea_lantern", (0, 14.7, 6.6), 1.5)
    for t in range(6):  # the fin down its back, and its tail
        add("body", SPINE, (0, 15.8 - 0.35 * t, -4.6 - 1.7 * t), (0.5, 3.4 - 0.35 * t, 1.1), qx(-0.5))
    for t in (-1, 0, 1):
        add("body", SPINE, (0, 8.6 + 2.6 * t, -16.2 - 0.4 * abs(t)), (0.6, 2.4, 4.6), qx(-0.45 * t))
    # what a guest is given: a napkin, a fork, a knife
    add("napkin", "white_wool", (0, 2.3, 3.6), (6.0, 3.6, 0.3), qx(-0.32))
    add("napkin", "white_wool", (0, 4.1, 3.1), (7.4, 0.7, 0.8), qx(-0.32))
    fx, kx = 7.4, -7.4
    add("fork", IRON, (fx, 7.6, 4.6), (0.5, 8.0, 0.4))
    add("fork", IRON, (fx, 11.8, 4.6), (2.4, 0.5, 0.4))
    for t in (-1, 0, 1):
        add("fork", IRON, (fx + 0.95 * t, 13.2, 4.6), (0.42, 2.8, 0.4))
    add("knife", "dark_oak_planks", (kx, 5.2, 4.6), (0.7, 3.4, 0.6))
    add("knife", IRON, (kx + 0.15, 10.2, 4.6), (1.3, 6.8, 0.25))
    add("knife", IRON, (kx - 0.15, 14.0, 4.6), (0.7, 1.0, 0.25))
    return out


def frame(parts, gape=0.1, look=(0, 0), lid=-0.5, lean=0.0, breath=0.0, whole=(), gone=(), arms=0.0, k=1.0, up=0.0):
    """The parts' poses with the mouth open by `gape`, the lids down by `lid`, the whole of it leaning; then `whole`."""
    top, low = Move(q=qx(-0.42 * gape), pivot=HINGE), Move(q=qx(0.62 * gape), pivot=HINGE)
    sway = Move(q=qx(lean), pivot=(0, 0, -5), shift=(0, breath, 0))
    hand = Move(q=qx(-arms), pivot=(0, 4.5, -1.0))
    moves = {"upper": (top, sway), "eye": (top, sway), "lure": (top, sway), "pupil": (Move(shift=(look[0], look[1], 0)), top, sway),
             "lid": (Move(shift=(0, lid, 0)), top, sway), "jaw": (low, sway), "body": (sway,), "napkin": (sway,), "fin": (hand, sway),
             "fork": (hand, sway), "knife": (hand, sway)}
    out = []
    for g, _, c, s, q in parts:
        for m in (*moves[g], *whole):
            c, q = m(c, q)
        out.append(pose([c[0] * k, c[1] * k + up, c[2] * k], [GONE if g in gone else a * k for a in s], q))
    return out


def rolled(a):
    """Over on its side by `a`, and as high off the floor as it is thick."""
    return (Move(q=qz(a), pivot=(0, 7.2, 0)), Move(shift=(0, -0.9 * min(1.0, abs(a)), 0)))


SIDEWAYS = 1.45
SHORE = (-7.0, 6.0, 21.0)  # from where it stands in the harbour to where it comes ashore, along its own axes


LIFT = 9  # the rig hangs from a point over its own floor: the parts are lit as that point is, and its feet are in the mud


def standing():
    """The rig, in the harbour and at the head of the table. `wait`: it stands; `burst`: what it wears comes down as a wave
    and runs ashore; `crash`: it topples; `lie`, `stir`, `heave`: the sea comes back to it; `rise`: it stands up again;
    `lean`, `swallow`: over the table; `gone`."""
    parts = body(1.8)
    f = lambda **a: frame(parts, **a)
    lie = lambda **a: f(**{"gape": 0.8, "lid": -2.6, "whole": rolled(SIDEWAYS), **a})
    none = f(gone={p[0] for p in parts})

    def wave(t):  # 0..1: down, and along
        flat, along = 1 - 0.75 * t, t * t
        out = []
        for p in f(gape=0.14 + 0.9 * t, lid=0.0):
            p = dict(p, translation=[p["translation"][0] + SHORE[0] * along, p["translation"][1] * flat + SHORE[1] * along,
                                     p["translation"][2] + SHORE[2] * along])
            out.append(p)
        return out

    clips = {
        "gone": (1, False, [none]),
        "wait": (20, True, [f(gape=0.14), f(gape=0.2, breath=0.3)]),
        "burst": (2, False, [wave(t / 12) for t in range(13)] + [none]),
        "crash": (2, False, [f(gape=0.5, lid=0.0, lean=-0.02 * t) for t in range(5)]
                  + [f(gape=0.5 + 0.03 * t, lid=-0.26 * t, whole=rolled(SIDEWAYS * (t / 10) ** 2)) for t in range(11)]
                  + [lie(breath=b) for b in (0.8, 0.0, 0.3, 0.0)]),
        "lie": (20, True, [lie(), lie(gape=0.78)]),
        "stir": (12, True, [lie(gape=0.6), lie(gape=0.5, breath=0.25), lie(gape=0.6, look=(0.4, 0), lid=-2.0)]),
        "heave": (6, True, [lie(gape=0.3, lid=-1.0), lie(gape=0.5, lid=-0.6, whole=rolled(SIDEWAYS - 0.18)), lie(gape=0.3, lid=-1.0, look=(-0.5, 0)),
                            lie(gape=0.4, lid=-0.6, whole=rolled(SIDEWAYS - 0.1))]),
        "rise": (3, False, [f(gape=0.4 + 0.05 * t, lid=-0.4, whole=rolled(SIDEWAYS * (1 - t / 14) ** 1.5)) for t in range(15)]),
        "lean": (20, True, [f(gape=0.12, lean=0.12), f(gape=0.18, lean=0.14, breath=0.2)]),
        "swallow": (2, False, [f(gape=0.12 + 0.088 * t, lid=0.0, lean=0.12 + 0.012 * t, whole=(Move(shift=(0, -0.2 * t, 0.55 * t)),)) for t in range(12)])}
    clips = {n: (t, loop, [[dict(p, translation=[p["translation"][0], round(p["translation"][1] - LIFT, 4), p["translation"][2]]) for p in fr] for fr in frames])
             for n, (t, loop, frames) in clips.items()}
    d = os.path.join(PREFABS, "rigs", NAME + "-angler")
    os.makedirs(d, exist_ok=True)
    doc = {"rig_version": 1, "parts": [{"id": "%s-%d" % (p[0], i), "kind": "block", "block": "minecraft:" + p[1]} for i, p in enumerate(parts)],
           "clips": {n: {"ticks_per_frame": t, "loop": loop, "frames": fr} for n, (t, loop, fr) in clips.items()},
           "provenance": {"generator": "campaigns/%s/design/generator/angler.py" % NAME, "source": "original", "spdx": "GPL-3.0-or-later"}}
    with open(os.path.join(d, "rig.json"), "w") as out:
        json.dump(doc, out, separators=(",", ":"), sort_keys=True)
        out.write("\n")
    return {n: 1 + (len(fr) - 1) * t for n, (t, _, fr) in clips.items()}


# --- the one that comes ashore ------------------------------------------------------------

SIZE = 0.5          # of the one in the harbour: it goes under the street's lamps
COATS = {3: "light_blue_stained_glass", 2: "moss_block", 1: "dead_brain_coral_block"}  # what it wears, from the outside in


def coat(n):
    """Plates over its back and sides, `n` deep. None on the mouth, which moves."""
    out, count = [], 20
    for i in range(count):
        y = 1 - 1.5 * (i + 0.5) / count
        a = i * 2.39996 + n
        r = math.sqrt(1 - y * y)
        d = (r * math.cos(a), y, r * math.sin(a))
        c = [C[k] + d[k] * (R[k] + 0.35 + 0.6 * n) for k in range(3)]
        if c[2] > HINGE[2] + 3.0:
            continue
        out.append(("coat-%d" % n, COATS[n], tuple(c), (3.7, 3.0, 3.7) if n == 3 else (3.0, 2.4, 3.0), qy(a)))
    return out


def walker():
    """`[(group, block, shut, open)]`: the parts with the mouth shut and open, half as big. Its own functions carry it."""
    skin, coats = body(3.0), [p for n in COATS for p in coat(n)]
    shut, wide = (frame(skin, gape=g, lid=l, k=SIZE) for g, l in ((0.1, -0.5), (1.0, 0.0)))
    rows = [(p[0], p[1], a, b) for p, a, b in zip(skin, shut, wide)]
    return rows + [(g, b, *[pose([v * SIZE for v in c], [v * SIZE for v in s], q)] * 2) for g, b, c, s, q in coats]


TICKS = standing()
