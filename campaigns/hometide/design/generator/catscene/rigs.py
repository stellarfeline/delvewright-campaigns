"""The scene's rigs: the Guest at the table, the paw, the Guest served, its bones, the three dishes and the last piece.

A rig is parts and keyframes; its origin is the mark cell's centre at its floor plane, `+z` its front. No clock, no random
source: a colour is a hash of the voxel."""
import json, math, os
import angler
from cells import h
from dsl import NAME, PREFABS
from rigs import GONE, ID, mul, pose, r5, rot, turn

qx, qy, qz = (lambda a: turn(0, a)), (lambda a: turn(1, a)), (lambda a: turn(2, a))


class Move:
    """Turn about a pivot, then shift, then scale about the origin."""

    def __init__(self, shift=(0, 0, 0), q=ID, pivot=(0, 0, 0), scale=(1, 1, 1)):
        self.shift, self.q, self.pivot, self.scale = shift, q, pivot, scale

    def __call__(self, c, s, q):
        v = rot(self.q, [a - p for a, p in zip(c, self.pivot)])
        return ([(a + p + d) * k for a, p, d, k in zip(v, self.pivot, self.shift, self.scale)],
                [a * k for a, k in zip(s, self.scale)], mul(self.q, q))


class Rig:
    def __init__(self, name):
        self.name, self.parts, self.clips = "cat-" + name, [], {}

    def add(self, group, block, centre, size, q=ID):
        self.parts.append((group, block, tuple(centre), tuple(size) if hasattr(size, "__len__") else (size,) * 3, q))

    def frame(self, moves=None, whole=()):
        out = []
        for g, _, c, s, q in self.parts:
            for m in (*(moves or {}).get(g, ()), *whole):
                c, s, q = m(c, s, q)
            out.append(pose(c, s, q))
        return out

    def gone(self):
        return [pose(c, (GONE,) * 3) for _, _, c, _, _ in self.parts]

    def clip(self, name, frames, ticks=1, loop=False):
        self.clips[name] = {"ticks_per_frame": ticks, "loop": loop, "frames": frames}

    def save(self):
        self.clip("gone", [self.gone()])
        d = os.path.join(PREFABS, "rigs", "%s-%s" % (NAME, self.name))
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "rig.json"), "w") as f:
            json.dump({"rig_version": 1, "clips": self.clips,
                       "parts": [{"id": "%s-%d" % (g, i), "kind": "block", "block": "minecraft:" + b} for i, (g, b, *_) in enumerate(self.parts)],
                       "provenance": {"generator": "campaigns/%s/design/generator/catscene/rigs.py" % NAME, "source": "original",
                                      "spdx": "GPL-3.0-or-later"}}, f, separators=(",", ":"), sort_keys=True)
            f.write("\n")
        return self


def shell(rig, group, block, c, r, v, grow=0.05, keep=lambda p: True):
    """The skin of a ball, in voxels of `v`. `block` is a name, or answers one for a point."""
    ins = lambda p: sum(((a - b) / q) ** 2 for a, b, q in zip(p, c, r)) <= 1.0
    n = [math.ceil(a / v) for a in r]
    for i in range(-n[0], n[0] + 1):
        for j in range(-n[1], n[1] + 1):
            for k in range(-n[2], n[2] + 1):
                p = (c[0] + i * v, c[1] + j * v, c[2] + k * v)
                if ins(p) and keep(p) and not all(ins([p[a] + (d if a == b else 0) for a in range(3)]) for b in range(3) for d in (v, -v)):
                    rig.add(group, block(p) if callable(block) else block, p, v + grow)


STEPS = [(0.97, 0.34, 0.34), (0.82, 0.52, 0.52), (0.45, 0.70, 0.70)]  # half sizes, each turned three ways


def ball(rig, group, block, c, r):
    """Something round, in steps, out of few boxes."""
    for a, b, d in STEPS:
        for size in ((a, b, d), (b, a, d), (b, d, a)):
            rig.add(group, block, c, [2 * r * v for v in size])


# --- the Guest, at the head of the table ---------------------------------------------------

LIFT = angler.LIFT
SIT = 0.12  # how far it leans over the table when it waits


def guest():
    """`lean`, `open`: what everybody expects. `stare`, `shut`, `glance`: it is looked at. `up`, `flat`: and that is that."""
    parts = angler.body(1.8)
    f = lambda **a: [dict(p, translation=[p["translation"][0], r5(p["translation"][1] - LIFT), p["translation"][2]])
                     for p in angler.frame(parts, **a)]
    none = [dict(p, scale=[GONE] * 3) for p in f()]
    down, wide = (0, -0.62), -0.2
    clips = {
        "gone": (1, False, [none]),
        "lean": (20, True, [f(gape=0.12, lean=SIT), f(gape=0.18, lean=0.14, breath=0.2)]),
        "open": (5, False, [f(gape=0.14 + 0.92 * (t / 12) ** 1.3, lid=0.4 * t / 12 - 0.5, lean=SIT + 0.08 * t / 12) for t in range(13)]),
        "stare": (3, False, [f(gape=1.06, lid=0.0, lean=0.2), f(gape=1.0, look=down, lid=0.3, lean=0.14)]),
        # its mouth shuts by itself, slowly, as if nobody would notice
        "shut": (6, False, [f(gape=1.0 - 0.96 * t / 10, look=down, lid=0.3, lean=0.14 - 0.16 * t / 10) for t in range(11)]),
        "glance": (4, False, [f(gape=0.04, look=down, lid=0.3, lean=-0.02)] + [f(gape=0.04, look=(0.75, -0.2), lid=0.3, lean=-0.02)] * 4
                   + [f(gape=0.04, look=(-0.75, -0.2), lid=0.3, lean=-0.02)] * 4 + [f(gape=0.04, look=down, lid=0.3, lean=-0.02)]),
        "up": (3, False, [f(gape=0.04, look=down, lid=0.3, lean=-0.02), f(gape=0.25, look=(0, 0.62), lid=0.4, lean=-0.10)])}
    flat = [dict(p, translation=[r5(p["translation"][0] * 1.15), r5((p["translation"][1] + LIFT) * 0.04 - LIFT), r5(p["translation"][2] * 1.1)],
                 scale=[p["scale"][0], r5(p["scale"][1] * 0.05), p["scale"][2]], left_rotation=list(ID)) for p in f(gape=0.1)]
    clips["flat"] = (2, False, [clips["up"][2][-1], flat, none])
    d = os.path.join(PREFABS, "rigs", NAME + "-cat-guest")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "rig.json"), "w") as out:
        json.dump({"rig_version": 1, "parts": [{"id": "%s-%d" % (p[0], i), "kind": "block", "block": "minecraft:" + p[1]} for i, p in enumerate(parts)],
                   "clips": {n: {"ticks_per_frame": t, "loop": loop, "frames": fr} for n, (t, loop, fr) in clips.items()},
                   "provenance": {"generator": "campaigns/%s/design/generator/catscene/rigs.py" % NAME, "source": "original", "spdx": "GPL-3.0-or-later"}},
                  out, separators=(",", ":"), sort_keys=True)
        out.write("\n")


# --- the paw -----------------------------------------------------------------------------------

FUR, STRIPE, SOCK, BEAN, CLAW = "light_gray_wool", "gray_wool", "white_wool", "pink_wool", "bone_block[axis=y]"
FALL = 50  # ticks from the first of it to the blow


def paw():
    """Her own forepaw, as big as the cathedral: four round toes in a white sock, and an arm that goes up out of sight."""
    r = Rig("paw")
    # the arm comes from behind and above, narrow at the wrist, striped as she is
    for j in range(16):
        y, z = 9.0 + 4.0 * j, -6.5 - 1.15 * j - 0.03 * j * j
        rad = 4.7 + 0.16 * j
        for t in range(16):
            a = 2 * math.pi * t / 16
            r.add("arm", STRIPE if j % 4 == 2 else FUR, (rad * 1.12 * math.sin(a), y, z + rad * math.cos(a)), (2.3 + 0.08 * j, 4.4, 1.5), mul(qx(-0.3), qy(a)))
    for x, y, z, rad in ((-4.4, 4.4, -0.6, 5.0), (4.4, 4.4, -0.6, 5.0), (0, 5.6, -1.6, 6.2)):
        ball(r, "paw", SOCK, (x, y, z), rad)
    for x, z, y in ((-7.7, 5.2, 2.9), (-2.65, 8.2, 3.2), (2.65, 8.2, 3.2), (7.7, 5.2, 2.9)):
        ball(r, "toe", SOCK, (x, y, z), 3.0)
        r.add("bean", BEAN, (x, -0.1, z + 0.8), (2.7, 0.9, 3.0), qy(x * 0.05))
        r.add("bean", BEAN, (x, -0.1, z + 0.8), (1.9, 0.9, 3.8), qy(x * 0.05))
        r.add("claw", CLAW, (x, 1.0, z + 3.1), (0.6, 0.8, 1.5), qx(0.5))
    for x, z in ((-5.2, 6.0), (0.0, 7.6), (5.2, 6.0)):  # the dark line where two toes meet
        r.add("toe", STRIPE, (x, 3.0, z), (0.7, 5.4, 5.2))
    for w, d, z in ((8.8, 3.2, -1.8), (6.4, 3.0, 0.0), (3.6, 2.6, 1.6)):  # the big pad
        r.add("bean", BEAN, (0, -0.5, z), (w, 1.6, d))

    k = 1.2

    def at(y, squash=1.0, tilt=0.0):
        """`y` over the ground; `tilt`: how far its toes are lifted, so that whoever is under it sees the pads."""
        return r.frame(whole=(Move(q=qx(-tilt), pivot=(0, 2.0, -6.0), shift=(0, y / k, 0), scale=(k, k * squash, k)),))

    # it comes down out of the dark with its pads showing, slowly enough to be read, and then all at once
    n = 46
    way = [70 + (17 - 70) * (1 - (1 - t / 16) ** 2) for t in range(16)] + [17 - 0.12 * t for t in range(n - 19)] + [10.0, 5.0, 1.0]
    r.clip("high", [at(70, tilt=1.1)])
    r.clip("fall", [at(y, tilt=1.1 if t < n - 3 else 1.1 * (n - 1 - t) / 3) for t, y in enumerate(way)] + [at(0), at(0, 0.82), at(0, 0.93), at(0)])
    assert len(way) == n
    r.save()
    return n


# --- what she made of it ---------------------------------------------------------------------------

COOKED = {"spine": "brown_terracotta", "lamp": "honeycomb_block", "tooth": angler.TOOTH, "throat": "brown_terracotta", "tongue": "pink_terracotta",
          "back": ("brown_terracotta", "terracotta", "brown_terracotta"), "side": ("orange_terracotta", "terracotta", "orange_terracotta"),
          "belly": ("smooth_sandstone", "smooth_red_sandstone", "smooth_sandstone")}
RAW = {angler.SPINE: "spine", "sea_lantern": "lamp", angler.TOOTH: "tooth", "black_concrete": "throat", "crimson_hyphae[axis=y]": "tongue"}


def cooked(g, b, c, s, i):
    if s[0] == s[1] == s[2] == 1.8:  # its hide, with the bars of the grill over it
        if round((c[2] + 5.0) / 1.8) % 3 == 0 and c[1] > 5.5:
            return "black_terracotta"
        tone = COOKED["back" if c[1] > 11.5 else "side" if c[1] > 5.5 else "belly"]
        return tone[int(h(961, i, 0) * len(tone))]
    return "white_concrete" if g == "eye" else COOKED[RAW.get(b, "spine")]


def platter():
    r = Rig("platter")
    k, up = 0.40, 0.35
    gape, lift = Move(q=qx(0.42), pivot=angler.HINGE), Move(q=qx(-0.2), pivot=angler.HINGE)
    for i, (g, b, c, s, q) in enumerate(angler.body(1.8)):
        if g in ("pupil", "napkin", "fork", "knife", "fin"):
            continue
        block = cooked(g, b, c, s, i)
        for m in {"jaw": (gape,), "upper": (lift,), "eye": (lift,), "lid": (lift,), "lure": (lift,)}.get(g, ()):
            c, s, q = m(c, s, q)
        r.add("fish", block, (c[0] * k, (c[1] - 1.4) * k + up, (c[2] + 5.0) * k), [a * k for a in s], q)
    r.add("lemon", "yellow_concrete", (0, 2.0, 3.75), 1.2, mul(qy(0.5), qx(0.4)))
    for t in range(28):  # the plate
        a = 2 * math.pi * t / 28
        r.add("plate", "iron_block", (4.1 * math.sin(a), 0.22, 5.8 * math.cos(a)), (1.25, 0.3, 1.25), qy(math.atan2(4.1 * math.sin(a), 5.8 * math.cos(a))))
    r.add("plate", "smooth_quartz", (0, 0.12, 0), (7.2, 0.22, 7.8))
    r.add("plate", "smooth_quartz", (0, 0.11, 0), (5.0, 0.22, 10.4))
    for t in range(16):  # greens, and slices of lemon
        a = 2 * math.pi * (t + 0.5) / 16
        x, z = 3.4 * math.sin(a), 4.9 * math.cos(a)
        if t % 4 == 1:
            r.add("lemon", "yellow_concrete_powder", (x, 0.65, z), 0.62, mul(qy(a), qx(0.6)))
        else:
            r.add("green", ("moss_block", "azalea_leaves", "oak_leaves")[t % 3], (x, 0.6, z), 0.55 + 0.4 * h(962, t, 0), qy(a * 3))
    r.clip("served", [r.frame()])
    return r.save()


def bones():
    """The fish it was, longer than the cathedral: skull, spine, ribs, tail."""
    r = Rig("bones")
    bone, length = "bone_block[axis=y]", 40.0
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
        for block, c, size, q in (
                (bone, (2.0, 5.9, 1.2), (2.2, 1.0, 5.4), qx(0.25)), (bone, (3.2, 4.4, 3.0), (0.9, 3.0, 1.4), ID),
                (bone, (3.2, 4.4, 0.1), (0.9, 3.0, 0.9), ID), ("black_concrete", (2.75, 4.5, 1.6), (0.7, 1.9, 2.0), ID),
                (bone, (2.8, 0.7, -0.4), (0.9, 1.2, 7.0), qy(0.22 * s)), (bone, (2.7, 2.9, 0.8), (1.2, 0.8, 5.4), ID)):
            r.add("skull", block, (s * c[0], c[1], z + c[2]), size, q)
        for t in range(4):
            r.add("tooth", "calcite", (s * (1.2 + 0.42 * t), 2.0, z - 1.9 + 1.2 * t), (0.38, 1.4, 0.38), qy(0.78))
            r.add("tooth", "calcite", (s * (1.4 + 0.42 * t), 1.7, z - 3.4 + 1.3 * t), (0.38, 1.2, 0.38), qy(0.78))
    r.add("skull", bone, (0, 5.4, z + 3.4), (4.4, 1.4, 1.6))
    r.add("skull", bone, (0, 0.7, z - 3.8), (3.4, 1.2, 0.9))
    r.clip("lie", [r.frame()])
    return r.save()


# --- the dishes: a slide in taps, an overhang, a fall ------------------------------------------------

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


def stew(r):
    r.add("pot", "cauldron", (0, 0.28, 0), (0.62, 0.56, 0.62))
    r.add("stew", "brown_concrete_powder", (0, 0.44, 0), (0.50, 0.06, 0.50))
    for t in range(6):
        a = t * 1.05
        r.add("stew", ("white_concrete_powder", "orange_concrete", "white_concrete_powder")[t % 3], (0.14 * math.sin(a), 0.50, 0.14 * math.cos(a)),
              0.13, mul(qy(a), qx(0.4)))
    r.add("stew", "moss_block", (0, 0.56, 0), (0.08, 0.05, 0.08), qy(0.6))


def cakes(r):
    plate(r, 0.92)
    for t, (x, y, z) in enumerate(((-0.17, 0.17, -0.12), (0.17, 0.17, -0.12), (0, 0.17, 0.2), (0.0, 0.33, 0.0))):
        r.add("cake", "orange_concrete_powder", (x, y, z), (0.30, 0.13, 0.30), qy(0.4 * t))
        r.add("cake", "honeycomb_block", (x, y + 0.075, z), (0.24, 0.03, 0.24), qy(0.4 * t + 0.78))


# dish: how it is built, how far its middle stands from the mark's cell centre towards the edge, the taps (tick, slide), and
# how long until the last of it goes over
DISHES = {"chicken": (chicken, 0.45, [(0, 0.28), (13, 0.28), (26, 0.28)], 46), "stew": (stew, 0.45, [(0, 0.42), (10, 0.42)], 22),
          "cakes": (cakes, 0.45, [(0, 0.86)], 3)}
EDGE = 1.5  # from the middle row's centre to the table's edge


def slide(name):
    """The taps, then the last push and the drop. Answers the tick of the crash."""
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
    y, vy, a, va = 0.0, 0.0, 0.0, 0.0
    while y > -1.0:
        z += 0.075
        if z > EDGE - 0.05:
            va += 0.02
            a += va
            vy -= 0.055
            y += vy
        path.append((z, max(-1.0, y), min(a, 2.2)))
    r.clip("rest", [r.frame(whole=(Move(shift=(0, 0, z0)),))])
    r.clip("push", [r.frame(whole=(Move(shift=(0, y, z), q=qx(a)),)) for z, y, a in path] + [r.gone()])
    r.save()
    return len(path)


def last_piece():
    """The last piece: it slides to the edge before you, tips a little, and stays. And a plate at every place."""
    r = Rig("last-piece")
    plate(r, 0.92)
    r.add("fish", "orange_terracotta", (0, 0.20, 0), (0.42, 0.18, 0.5))
    for z in (-0.1, 0.1):
        r.add("fish", "black_terracotta", (0, 0.215, z), (0.425, 0.17, 0.07))
    r.add("fish", "smooth_sandstone", (0, 0.13, 0.27), (0.36, 0.12, 0.1))
    r.add("green", "moss_block", (0.3, 0.13, 0.12), 0.11)
    for x, z in ((-1, -3), (-1, -8), (1, -8), (-1, -11), (1, -11), (-1, -14), (1, -14), (-1, -17)):  # and what is left on it
        r.add("set", "smooth_quartz", (x, 0.03, z), (0.8, 0.06, 0.58))
        r.add("set", "smooth_quartz", (x, 0.03, z), (0.58, 0.06, 0.8))
        r.add("set", "bone_block[axis=x]", (x, 0.1, z), (0.42, 0.06, 0.06), qy(0.4 * z))
        for k in (-1, 0, 1):
            r.add("set", "bone_block[axis=x]", (x + 0.11 * k, 0.1, z + 0.005 * k * z), (0.04, 0.05, 0.22), qy(0.4 * z))
    z, frames = -0.7, []
    for at in range(34):
        for start, d in ((0, 0.36), (12, 0.36), (24, 0.34)):
            if start <= at < start + 4:
                z += d * (0.4, 0.3, 0.2, 0.1)[at - start]
        frames.append((z, 0.0))
    frames += [(z, 0.22 * math.exp(-t / 7) * math.sin(t * 0.8)) for t in range(24)]

    def held(z, a):
        m = (Move(shift=(0, 0, z), q=qx(max(0.0, a)), pivot=(0, 0, 0.1)),)
        return r.frame({g: m for g in ("plate", "fish", "green")})

    r.clip("rest", [held(-0.7, 0)])
    r.clip("offer", [held(*f) for f in frames])
    return r.save()


def sheet():
    """By day, at the pond: a bedsheet on its line, three blocks of it, between her and the sun. `hang` breathes a little."""
    r = Rig("sheet")
    for z in (-2, 2):
        r.add("post", "spruce_fence[east=false,north=false,south=false,west=false,waterlogged=false]", (0, 0.5, z), 1.0)
        r.add("post", "spruce_fence[east=false,north=false,south=false,west=false,waterlogged=false]", (0, 1.5, z), 1.0)
    r.add("post", "light_gray_wool", (0, 1.92, 0), (0.05, 0.05, 4.0))
    n = 11
    for k in range(n):
        z = -1.4 + 2.8 * k / (n - 1)
        r.add("cloth%d" % k, "white_wool" if k % 5 != 2 else "light_blue_wool", (0, 1.1, z), (0.16 + 0.02 * (k % 2), 1.62, 2.8 / (n - 1) + 0.01))
    frames = [r.frame({"cloth%d" % k: (Move(q=qz(0.07 * math.sin(2 * math.pi * (t / 24 - k / n)) + 0.05), pivot=(0, 1.92, 0)),) for k in range(n)})
              for t in range(24)]
    r.clip("hang", frames, 4, True)
    bare = r.frame()
    r.clip("bare", [[pose(c, (GONE,) * 3) if g.startswith("cloth") else f for (g, _, c, _, _), f in zip(r.parts, bare)]])
    return r.save()


def write():
    """Every rig. Answers `(the tick the paw lands on in its fall, {dish: the tick its plate breaks})`."""
    guest(), platter(), bones(), last_piece(), sheet()
    return paw(), {n: slide(n) for n in DISHES}


if __name__ == "__main__":
    print(write())
