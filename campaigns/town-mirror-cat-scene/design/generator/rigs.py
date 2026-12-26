"""The scene's assembly rigs: the Guest, the paw, the Guest served, its bones,
the three dishes and the last piece.

A rig is parts and keyframes (engine `docs/reference/compiler.md`, the rig
library): its origin is the mark cell's centre at its floor plane, `+z` its
front. Everything is built of whole blocks at a scale; no clock, no random
source: a colour is a hash of the voxel.
"""
import json, math, os
from place import PREFABS, NAME
from piece import h

ID = (0.0, 0.0, 0.0, 1.0)
GONE = 0.001
SPDX = "GPL-3.0-or-later"


def r6(v):
    return round(v, 5) + 0.0


def qx(a):
    return (math.sin(a / 2), 0.0, 0.0, math.cos(a / 2))


def qy(a):
    return (0.0, math.sin(a / 2), 0.0, math.cos(a / 2))


def qz(a):
    return (0.0, 0.0, math.sin(a / 2), math.cos(a / 2))


def mul(a, b):
    ax, ay, az, aw = a
    bx, by, bz, bw = b
    return (aw * bx + ax * bw + ay * bz - az * by, aw * by - ax * bz + ay * bw + az * bx,
            aw * bz + ax * by - ay * bx + az * bw, aw * bw - ax * bx - ay * by - az * bz)


def rot(q, v):
    x, y, z, w = q
    tx, ty, tz = 2 * (y * v[2] - z * v[1]), 2 * (z * v[0] - x * v[2]), 2 * (x * v[1] - y * v[0])
    return (v[0] + w * tx + y * tz - z * ty, v[1] + w * ty + z * tx - x * tz, v[2] + w * tz + x * ty - y * tx)


def pose(centre, size, q=ID):
    half = rot(q, [s / 2 for s in size])
    return {"translation": [r6(c - a) for c, a in zip(centre, half)], "left_rotation": [r6(v) for v in q],
            "scale": [r6(max(GONE, s)) for s in size], "right_rotation": list(ID)}


class Move:
    """Turn about a pivot, then shift; and a scale about the origin on top."""

    def __init__(self, shift=(0, 0, 0), q=ID, pivot=(0, 0, 0), scale=(1, 1, 1)):
        self.shift, self.q, self.pivot, self.scale = shift, q, pivot, scale

    def __call__(self, centre, size, q):
        v = rot(self.q, [c - p for c, p in zip(centre, self.pivot)])
        c = [(a + p + s) * k for a, p, s, k in zip(v, self.pivot, self.shift, self.scale)]
        k = self.scale
        return c, [s * k[0] if k[0] == k[1] == k[2] else s * j for s, j in zip(size, k)], mul(self.q, q)


STILL = Move()


class Rig:
    def __init__(self, name):
        self.name, self.parts, self.clips = name, [], {}

    def add(self, group, block, centre, size, q=ID):
        if not hasattr(size, "__len__"):
            size = (size,) * 3
        self.parts.append((group, block, tuple(centre), tuple(size), q))

    def frame(self, moves=None, whole=STILL, hide=()):
        out, moves = [], moves or {}
        for g, _, c, s, q in self.parts:
            if g in hide:
                s = (GONE,) * 3
            for m in moves.get(g, ()):
                c, s, q = m(c, s, q)
            c, s, q = whole(c, s, q)
            out.append(pose(c, s, q))
        return out

    def gone(self):
        return [pose(c, (GONE,) * 3) for _, _, c, _, _ in self.parts]

    def clip(self, name, frames, ticks=1, loop=False):
        self.clips[name] = {"ticks_per_frame": ticks, "loop": loop, "frames": frames}

    def save(self):
        d = os.path.join(PREFABS, "rigs", f"{NAME}-{self.name}")
        os.makedirs(d, exist_ok=True)
        doc = {"rig_version": 1, "clips": self.clips,
               "parts": [{"id": f"{g}-{i}", "kind": "block", "block": "minecraft:" + b}
                         for i, (g, b, *_) in enumerate(self.parts)],
               "provenance": {"generator": f"campaigns/{NAME}/design/generator/rigs.py", "source": "original",
                              "spdx": SPDX}}
        with open(os.path.join(d, "rig.json"), "w") as f:
            json.dump(doc, f, separators=(",", ":"), sort_keys=True)
            f.write("\n")
        return self


def pick(row, *k):
    return row[int(h(*k) * len(row))]


# ---- the Guest: an angler from the deep, the height of a house ---------------

C, R, V = (0.0, 8.6, -5.0), (7.2, 7.0, 9.4), 1.8
HINGE = (0.0, 7.0, -3.0)
RAW = {"back": ("dark_prismarine", "dark_prismarine", "prismarine_bricks", "cyan_terracotta"),
       "side": ("cyan_terracotta", "prismarine_bricks", "dark_prismarine", "light_blue_terracotta"),
       "belly": ("light_gray_terracotta", "white_terracotta", "light_blue_terracotta"),
       "spine": "dark_prismarine", "tooth": "bone_block[axis=y]", "lamp": "sea_lantern", "throat": "black_concrete",
       "tongue": "crimson_hyphae[axis=y]", "white": "white_concrete", "pupil": "black_concrete"}
DONE = {"back": ("brown_terracotta", "terracotta", "brown_terracotta"),
        "side": ("orange_terracotta", "terracotta", "orange_terracotta"),
        "belly": ("smooth_sandstone", "smooth_red_sandstone", "smooth_sandstone"),
        "spine": "brown_terracotta", "tooth": "bone_block[axis=y]", "lamp": "honeycomb_block",
        "throat": "brown_terracotta", "tongue": "pink_terracotta", "white": "white_concrete", "pupil": "white_concrete"}


def inside(p):
    return sum(((a - c) / r) ** 2 for a, c, r in zip(p, C, R)) <= 1.0


def angler(rig, skin, cooked=False):
    n = 7
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            for k in range(-n, n + 1):
                p = (C[0] + i * V, C[1] + j * V, C[2] + k * V)
                if not inside(p) or all(inside([p[a] + (d if a == b else 0) for a in range(3)])
                                        for b in range(3) for d in (V, -V)):
                    continue
                front = p[2] > HINGE[2]
                group = ("upper" if p[1] > HINGE[1] else "jaw") if front else "body"
                tone = "back" if p[1] > 11.5 else "side" if p[1] > 5.5 else "belly"
                block = pick(skin[tone], "fish", i, j, k)
                if cooked and k % 3 == 0 and p[1] > 5.5:
                    block = "black_terracotta"  # the bars of the grill
                rig.add(group, block, p, V)
    rig.add("body", skin["throat"], (0, 7.6, -5.4), (12.0, 10.5, 1.2))
    rig.add("jaw", skin["tongue"], (0, 4.0, -0.6), (4.2, 0.9, 6.0))
    for s, lo in ((1, "upper"), (-1, "jaw")):
        count = 11 if s == 1 else 10
        for t in range(count):
            a = math.radians(-68 + 136 * t / (count - 1))
            x, z = 7.0 * math.sin(a), C[2] + 9.5 * math.cos(a)
            size = 1.5 + 1.3 * h("tooth", s, t)
            y = HINGE[1] + (0.7 if s == 1 else 0.1) - s * size / 2
            rig.add(lo, skin["tooth"], (x, y, z), (0.5, size, 0.5), qy(a + math.pi / 4))
    for s in (-1, 1):
        rig.add("eye", skin["white"], (4.1 * s, 12.9, 2.2), 3.7, qy(0.3 * s))
        rig.add("pupil", skin["pupil"], (4.1 * s + 0.52 * s, 12.9, 3.9), (1.7, 1.7, 0.6), qy(0.3 * s))
        rig.add("lid", skin["spine"], (4.1 * s, 15.0, 2.3), (4.1, 0.9, 4.1), qy(0.3 * s))
    # the rod and its lamp
    for t in range(12):
        a = math.pi * t / 11
        rig.add("lure", skin["spine"], (0, 15.6 + 3.4 * math.sin(a), 1.2 - 5.4 * math.cos(a)), 0.55)
    rig.add("lure", skin["spine"], (0, 15.9, 6.6), (0.35, 1.4, 0.35))
    rig.add("lure", skin["lamp"], (0, 14.7, 6.6), 1.5)
    for t in range(6):  # the fin down its back
        rig.add("body", skin["spine"], (0, 15.8 - 0.35 * t, -4.6 - 1.7 * t), (0.5, 3.4 - 0.35 * t, 1.1), qx(-0.5))
    for t in (-1, 0, 1):
        rig.add("body", skin["spine"], (0, 8.6 + 2.6 * t, -16.2 - 0.4 * abs(t)), (0.6, 2.4, 4.6), qx(-0.45 * t))


def guest():
    r = Rig("guest")
    angler(r, RAW)
    for s in (-1, 1):  # its fins, laid on either side of the table like hands
        for t in range(4):
            r.add("fin", "dark_prismarine", (s * (6.6 + 0.55 * t), 3.6 - 0.35 * t, 2.2 + 0.2 * t), (0.7, 0.6, 5.6 - 0.8 * t),
                  mul(qy(s * (0.12 * t - 0.1)), qx(0.35)))
        r.add("fin", "prismarine_bricks", (s * 7.2, 4.6, -1.0), (2.2, 2.2, 3.0), qx(0.4))
    # and what a guest is given: a napkin, a fork, a knife
    r.add("napkin", "white_wool", (0, 2.3, 3.6), (6.0, 3.6, 0.3), qx(-0.32))
    r.add("napkin", "white_wool", (0, 4.1, 3.1), (7.4, 0.7, 0.8), qx(-0.32))
    fx, kx = 7.4, -7.4
    r.add("fork", "iron_block", (fx, 7.6, 4.6), (0.5, 8.0, 0.4))
    r.add("fork", "iron_block", (fx, 11.8, 4.6), (2.4, 0.5, 0.4))
    for t in (-1, 0, 1):
        r.add("fork", "iron_block", (fx + 0.95 * t, 13.2, 4.6), (0.42, 2.8, 0.4))
    r.add("fork", "dark_oak_planks", (kx, 5.2, 4.6), (0.7, 3.4, 0.6))
    r.add("fork", "iron_block", (kx + 0.15, 10.2, 4.6), (1.3, 6.8, 0.25))
    r.add("fork", "iron_block", (kx - 0.15, 14.0, 4.6), (0.7, 1.0, 0.25))

    def face(gape, look=(0, 0), lid=0.0, lean=0.0, breath=0.0):
        up, down = Move(q=qx(-0.42 * gape), pivot=HINGE), Move(q=qx(0.62 * gape), pivot=HINGE)
        sway = Move(q=qx(lean), pivot=(0, 0, -8), shift=(0, breath, 0))
        cut = {"rest": (up, sway)}
        return r.frame({"upper": cut["rest"], "eye": cut["rest"], "lure": cut["rest"],
                        "pupil": (Move(shift=(look[0], look[1], 0)), up, sway),
                        "lid": (Move(shift=(0, lid, 0)), up, sway), "jaw": (down, sway), "body": (sway,),
                        "napkin": (sway,), "fin": (Move(shift=(0, breath / 2, 0)),),
                        "fork": (Move(shift=(0, 0.35 * breath, 0)),)})

    down = (0, -0.62)
    r.clip("wait", [face(0.14, lid=-0.5), face(0.2, lid=-0.5, breath=0.25)], 20, True)
    r.clip("open", [face(0.14 + 0.86 * (t / 12) ** 1.4, lid=-0.5 - 0.5 * t / 12, lean=0.14 * t / 12) for t in range(13)], 5)
    r.clip("stare", [face(1.0, lid=-1.0, lean=0.14), face(1.0, down, 0.5, 0.14)], 3)
    # its mouth shuts by itself, slowly, as if nobody would notice
    r.clip("shut", [face(1.0 - 0.94 * t / 10, down, 0.5, 0.14 - 0.16 * t / 10) for t in range(11)], 6)
    side = (0.5, -0.1)
    r.clip("glance", [face(0.06, down, 0.5, -0.02)] + [face(0.06, side, 0.5, -0.02)] * 4 +
           [face(0.06, (-0.5, -0.1), 0.5, -0.02)] * 4 + [face(0.06, down, 0.5, -0.02)], 4)
    r.clip("up", [face(0.06, down, 0.5, -0.02), face(0.25, (0, 0.62), 0.7, -0.10)], 3)
    r.clip("flat", [face(0.25, (0, 0.62), 0.7, -0.10),
                    [dict(p, translation=[p["translation"][0] * 1.15, r6(p["translation"][1] * 0.04), p["translation"][2] * 1.1],
                          scale=[p["scale"][0], r6(p["scale"][1] * 0.05), p["scale"][2]], left_rotation=list(ID))
                     for p in face(0.1)], r.gone()], 2)
    r.clip("gone", [r.gone()])
    return r.save()


# ---- the paw ------------------------------------------------------------------

def paw():
    r = Rig("paw")
    fur, dark = "light_gray_wool", "gray_wool"
    for j in range(6):  # the leg, up into the dark, wider as it goes
        for t in range(16):
            a = 2 * math.pi * t / 16
            rad = 6.0 + 0.45 * j
            r.add("leg", fur, (rad * math.sin(a), 12.0 + 10 * j, -2.5 + rad * math.cos(a)), (2.8 + 0.25 * j, 10.6, 1.8),
                  mul(qy(a), qx(0.055)))
    v, c, rr = 2.5, (0.0, 5.0, 0.0), (9.4, 5.4, 8.6)
    ins = lambda p: sum(((a - b) / q) ** 2 for a, b, q in zip(p, c, rr)) <= 1.0
    for i in range(-5, 6):
        for j in range(-3, 4):
            for k in range(-5, 6):
                p = (c[0] + i * v, c[1] + j * v, c[2] + k * v)
                if ins(p) and not all(ins([p[a] + (d if a == b else 0) for a in range(3)]) for b in range(3) for d in (v, -v)):
                    r.add("paw", fur, p, v + 0.05)
    for x in (-7.8, -2.7, 2.7, 7.8):  # four round toes, a dark line where they meet
        w, c, rr = 1.25, (x, 3.4, 8.0 if abs(x) < 5 else 5.6), (3.0, 3.6, 4.2)
        ball = lambda p: sum(((a - b) / q) ** 2 for a, b, q in zip(p, c, rr)) <= 1.0
        for i in range(-3, 4):
            for j in range(-3, 4):
                for k in range(-2, 5):
                    p = (c[0] + i * w, c[1] + j * w, c[2] + k * w)
                    if ball(p) and not all(ball([p[a] + (d if a == b else 0) for a in range(3)]) for b in range(3) for d in (w, -w)):
                        r.add("toe", fur, p, w + 0.03)
        r.add("bean", "pink_wool", (x, 0.55, c[2] + 0.6), (3.0, 1.0, 3.4), qy(x * 0.05))
        r.add("claw", "bone_block[axis=y]", (x, 1.5, c[2] + 4.5), (0.7, 0.8, 2.2), qx(0.5))
    for x in (-5.25, 0.0, 5.25):
        r.add("toe", dark, (x, 3.0, 7.6), (0.9, 5.6, 6.4))
    r.add("bean", "pink_wool", (0, 0.35, -0.4), (8.6, 1.0, 5.4))
    r.add("bean", "pink_wool", (0, 0.36, 1.6), (5.4, 1.0, 4.4))

    # its root is the Guest's own mark, so that one light lights both; it stands behind it
    def at(y, squash=1.0, tilt=0.0):
        k = 1.12
        return r.frame(whole=Move(shift=(0, y / k, -5.0), scale=(k, k, k) if squash == 1 else (k, k * squash, k),
                                  q=qx(-tilt), pivot=(0, 4.0, -4.0)))

    # it comes down out of the dark with its pads showing, slowly enough to be read, and then all at once
    high, n = 62.0, 28
    way = [high * (1 - t / 14) + 15 * t / 14 for t in range(14)] + [15, 14.6, 14.4, 14.3, 14.2, 14.2, 14.1, 14.1, 14, 14, 14, 10, 5.5, 1.5]
    fall = [at(y, tilt=0.95 if t < 25 else 0.95 * (27 - t) / 3 + 0.05) for t, y in enumerate(way)]
    r.clip("high", [at(high, tilt=0.95)])
    r.clip("fall", fall + [at(0), at(0, 0.86), at(0, 0.94), at(0)])
    r.clip("gone", [r.gone()])
    return r.save()


# ---- what the cat made of it ---------------------------------------------------

def platter():
    r = Rig("platter")
    raw = Rig("x")
    angler(raw, DONE, cooked=True)
    k, up = 0.40, 0.35
    gape = Move(q=qx(0.42), pivot=HINGE)
    lift = Move(q=qx(-0.2), pivot=HINGE)
    for g, b, c, s, q in raw.parts:
        if g == "pupil":
            continue
        for m in {"jaw": (gape,), "upper": (lift,), "eye": (lift,), "lid": (lift,), "lure": (lift,)}.get(g, ()):
            c, s, q = m(c, s, q)
        # seated on the plate, its middle over the mark
        r.add("fish", b, (c[0] * k, (c[1] - 1.4) * k + up, (c[2] + 5.0) * k), [a * k for a in s], q)
    # what it holds in its mouth is what a roast holds in its mouth
    r.add("lemon", "yellow_concrete", (0, 2.0, 3.75), 1.2, mul(qy(0.5), qx(0.4)))
    n = 28
    for t in range(n):  # the plate
        a = 2 * math.pi * t / n
        r.add("plate", "iron_block", (4.1 * math.sin(a), 0.22, 5.8 * math.cos(a)), (1.25, 0.3, 1.25),
              qy(math.atan2(4.1 * math.sin(a), 5.8 * math.cos(a))))
    r.add("plate", "smooth_quartz", (0, 0.12, 0), (7.2, 0.22, 7.8))
    r.add("plate", "smooth_quartz", (0, 0.11, 0), (5.0, 0.22, 10.4))
    for t in range(16):  # greens, and slices of lemon
        a = 2 * math.pi * (t + 0.5) / 16
        x, z = 3.4 * math.sin(a), 4.9 * math.cos(a)
        if t % 4 == 1:
            r.add("lemon", "yellow_concrete_powder", (x, 0.65, z), 0.62, mul(qy(a), qx(0.6)))
        else:
            r.add("green", ("moss_block", "azalea_leaves", "oak_leaves")[t % 3], (x, 0.6, z), 0.55 + 0.4 * h("leaf", t),
                  qy(a * 3))
    r.clip("served", [r.frame()])
    r.clip("gone", [r.gone()])
    return r.save()


def bones():
    """The fish it was, longer than the cathedral: skull, spine, ribs, tail."""
    r = Rig("bones")
    bone = "bone_block[axis=y]"
    length = 40.0
    for t in range(20):  # the spine sags between two heaps
        z = -length / 2 + 4 + t * 1.75
        y = 3.4 + 0.9 * math.sin(math.pi * t / 19)
        r.add("spine", "bone_block[axis=z]", (0, y, z), (1.0, 1.0, 1.5))
        r.add("spine", bone, (0, y + 1.0, z - 0.3), (0.35, 1.5 - 0.05 * t, 0.5), qx(-0.4))
        if 2 <= t <= 15:
            b = 3.7 * math.sin(math.pi * (t + 1) / 19) ** 0.7
            for s in (-1, 1):
                r.add("rib", bone, (s * b * 0.45, y - 0.2, z), (b, 0.42, 0.42), qz(-0.25 * s))
                r.add("rib", bone, (s * b * 0.98, y - 1.75, z), (0.42, 3.0, 0.42), qz(0.12 * s))
    z = -length / 2 + 38
    for a in (-0.75, -0.3, 0.3, 0.75):  # tail fan
        r.add("tail", bone, (0, 3.8 + 3.4 * math.sin(a), z + 1.4 * math.cos(a)), (0.4, 0.5, 5.0), qx(-a))
    z = -length / 2
    for s in (-1, 1):  # skull: brow, cheeks, two empty eyes, the jaw on the ground
        r.add("skull", bone, (s * 2.0, 5.9, z + 1.2), (2.2, 1.0, 5.4), qx(0.25))
        r.add("skull", bone, (s * 3.2, 4.4, z + 3.0), (0.9, 3.0, 1.4))
        r.add("skull", bone, (s * 3.2, 4.4, z + 0.1), (0.9, 3.0, 0.9))
        r.add("skull", "black_concrete", (s * 2.75, 4.5, z + 1.6), (0.7, 1.9, 2.0))
        r.add("skull", bone, (s * 2.8, 0.7, z - 0.4), (0.9, 1.2, 7.0), qy(0.22 * s))
        r.add("skull", bone, (s * 2.7, 2.9, z + 0.8), (1.2, 0.8, 5.4))
        for t in range(4):
            r.add("tooth", "calcite", (s * (1.2 + 0.42 * t), 2.0, z - 1.9 + 1.2 * t), (0.38, 1.4, 0.38), qy(0.78))
            r.add("tooth", "calcite", (s * (1.4 + 0.42 * t), 1.7, z - 3.4 + 1.3 * t), (0.38, 1.2, 0.38), qy(0.78))
    r.add("skull", bone, (0, 5.4, z + 3.4), (4.4, 1.4, 1.6))
    r.add("skull", bone, (0, 0.7, z - 3.8), (3.4, 1.2, 0.9))
    r.clip("lie", [r.frame()])
    r.clip("gone", [r.gone()])
    return r.save()


# ---- the dishes: a slide in three taps, an overhang, a fall ------------------

def plate(r, d=0.92):
    r.add("plate", "smooth_quartz", (0, 0.03, 0), (d, 0.06, d * 0.72))
    r.add("plate", "smooth_quartz", (0, 0.03, 0), (d * 0.72, 0.06, d))
    r.add("plate", "white_concrete", (0, 0.075, 0), (d * 0.8, 0.05, d * 0.8), qy(math.pi / 4))


def chicken(r):
    plate(r, 1.0)
    gold = ("orange_terracotta", "honeycomb_block", "terracotta")
    r.add("bird", gold[0], (0, 0.30, 0), (0.46, 0.36, 0.60))
    r.add("bird", gold[2], (0, 0.45, 0.02), (0.36, 0.14, 0.46))
    for s in (-1, 1):
        r.add("bird", gold[0], (s * 0.27, 0.27, -0.08), (0.14, 0.2, 0.32), qx(0.3))
        r.add("bird", gold[1], (s * 0.19, 0.33, 0.33), (0.17, 0.19, 0.28), qx(-0.5))
        r.add("bird", "bone_block[axis=y]", (s * 0.19, 0.45, 0.50), (0.07, 0.07, 0.2), qx(-0.5))
        r.add("green", "moss_block", (s * 0.36, 0.14, 0.24), 0.15, qy(0.5))


def turnips(r):
    r.add("pot", "cauldron", (0, 0.28, 0), (0.62, 0.56, 0.62))
    r.add("stew", "brown_concrete_powder", (0, 0.44, 0), (0.50, 0.06, 0.50))
    for t in range(6):
        a = t * 1.05
        r.add("stew", ("white_concrete_powder", "orange_concrete", "white_concrete_powder")[t % 3],
              (0.14 * math.sin(a), 0.50, 0.14 * math.cos(a)), 0.13, mul(qy(a), qx(0.4)))
    r.add("stew", "moss_block", (0, 0.56, 0), (0.08, 0.05, 0.08), qy(0.6))


def cakes(r):
    plate(r, 0.92)
    for t, (x, y, z) in enumerate(((-0.17, 0.17, -0.12), (0.17, 0.17, -0.12), (0, 0.17, 0.2), (0.0, 0.33, 0.0))):
        r.add("cake", "orange_concrete_powder", (x, y, z), (0.30, 0.13, 0.30), qy(0.4 * t))
        r.add("cake", "honeycomb_block", (x, y + 0.075, z), (0.24, 0.03, 0.24), qy(0.4 * t + 0.78))


# dish: how far its middle stands from the mark's cell centre, towards the edge; the taps: (tick, slide)
DISHES = {
    "chicken": (chicken, 0.45, [(0, 0.28), (13, 0.28), (26, 0.28)], 46),
    "turnips": (turnips, 0.45, [(0, 0.42), (10, 0.42)], 22),
    "cakes": (cakes, 0.45, [(0, 0.86)], 3),
}
EDGE = 1.5  # from the middle row's centre to the table's edge


def slide(name):
    """`(frames, tick of the crash)`: the taps, then the last push and the drop."""
    build, z0, taps, last = DISHES[name]
    r = Rig(name)
    build(r)
    path, z = [], z0
    for t in range(last):
        for at, d in taps:
            if at <= t < at + 4:
                z += d * (0.4, 0.3, 0.2, 0.1)[t - at]
        path.append((z, 0.0, 0.0))
    # over: it tips about the edge, then falls to the ground a block down
    y, vy, a, va, vz = 0.0, 0.0, 0.0, 0.0, 0.075
    while y > -1.0:
        z += vz
        if z > EDGE - 0.05:
            va += 0.02
            a += va
            vy -= 0.055
            y += vy
        path.append((z, max(-1.0, y), min(a, 2.2)))
    frames = [r.frame(whole=Move(shift=(0, y, z), q=qx(a), pivot=(0, 0.0, 0))) for z, y, a in path]
    r.clip("rest", [r.frame(whole=Move(shift=(0, 0, z0)))])
    r.clip("push", frames + [r.gone()])
    r.clip("gone", [r.gone()])
    r.save()
    return len(path)


def last_piece():
    """The last piece: it slides to the edge before you, tips a little, and stays."""
    r = Rig("last-piece")
    plate(r, 0.92)
    r.add("fish", "orange_terracotta", (0, 0.20, 0), (0.42, 0.18, 0.5))
    r.add("fish", "black_terracotta", (0, 0.215, -0.1), (0.425, 0.17, 0.07))
    r.add("fish", "black_terracotta", (0, 0.215, 0.1), (0.425, 0.17, 0.07))
    r.add("fish", "smooth_sandstone", (0, 0.13, 0.27), (0.36, 0.12, 0.1))
    r.add("green", "moss_block", (0.3, 0.13, 0.12), 0.11)
    for x, z in ((1, -3), (-1, -3), (1, -6), (-1, -8), (1, -9)):  # a plate at every place, and what is left on it
        r.add("set", "smooth_quartz", (x, 0.03, z), (0.8, 0.06, 0.58))
        r.add("set", "smooth_quartz", (x, 0.03, z), (0.58, 0.06, 0.8))
        r.add("set", "bone_block[axis=x]", (x, 0.1, z), (0.42, 0.06, 0.06), qy(0.4 * z))
        for k in (-1, 0, 1):
            r.add("set", "bone_block[axis=x]", (x + 0.11 * k, 0.1, z + 0.05 * k * z / 9), (0.04, 0.05, 0.22), qy(0.4 * z))
    z, frames = -0.7, []
    for at in range(34):
        for start, d in ((0, 0.36), (12, 0.36), (24, 0.34)):
            if start <= at < start + 4:
                z += d * (0.4, 0.3, 0.2, 0.1)[at - start]
        frames.append((z, 0.0))
    for t in range(24):
        frames.append((z, 0.22 * math.exp(-t / 7) * math.sin(t * 0.8)))
    move = lambda z, a: (Move(shift=(0, 0, z), q=qx(max(0.0, a)), pivot=(0, 0, 0.1)),)
    turn = lambda z, a: r.frame({g: move(z, a) for g in ("plate", "fish", "green")})
    r.clip("rest", [turn(-0.7, 0)])
    r.clip("offer", [turn(*f) for f in frames])
    r.clip("gone", [r.gone()])
    return r.save()


def write():
    for r in (guest(), paw(), platter(), bones(), last_piece()):
        print(r.name, len(r.parts), "parts", {k: 1 + (len(c["frames"]) - 1) * c["ticks_per_frame"] for k, c in r.clips.items()})
    return {n: slide(n) for n in DISHES}


if __name__ == "__main__":
    print(write())
