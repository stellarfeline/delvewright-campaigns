"""What moves by day: the lamps on their winches, the casks up the hill, the dishes, the lighthouse's beam.

A rig is parts and keyframes. Its origin is the mark cell's centre at its floor plane, `+z` its front; every rig here
faces south, so its axes are the world's. No clock, no random source."""
import json, math, os
from dsl import NAME, PREFABS
from marks import CASKS, HOOK, LANES, MARKS, POST_HEIGHT, POSTS, ROLLS, walk

ID = (0.0, 0.0, 0.0, 1.0)
GONE = 0.001


def r5(v):
    return round(v, 5) + 0.0


def turn(axis, a):
    s = math.sin(a / 2)
    return tuple(s if i == axis else 0.0 for i in range(3)) + (math.cos(a / 2),)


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
    """A block of `size` turned by `q` about its own `centre`."""
    half = rot(q, [s / 2 for s in size])
    return {"translation": [r5(c - a) for c, a in zip(centre, half)], "left_rotation": [r5(v) for v in q],
            "scale": [r5(max(GONE, s)) for s in size], "right_rotation": list(ID)}


def save(name, blocks, clips):
    """`clips`: name: (ticks a frame, loops, frames)."""
    d = os.path.join(PREFABS, "rigs", "%s-%s" % (NAME, name))
    os.makedirs(d, exist_ok=True)
    doc = {"rig_version": 1, "parts": [{"id": "p%d" % i, "kind": "block", "block": "minecraft:" + b} for i, b in enumerate(blocks)],
           "clips": {n: {"ticks_per_frame": t, "loop": loop, "frames": f} for n, (t, loop, f) in clips.items()},
           "provenance": {"generator": "campaigns/%s/design/generator/rigs.py" % NAME, "source": "original", "spdx": "GPL-3.0-or-later"}}
    with open(os.path.join(d, "rig.json"), "w") as f:
        json.dump(doc, f, separators=(",", ":"), sort_keys=True)
        f.write("\n")


# --- the lamps -----------------------------------------------------------------

RISE = 40  # ticks from the ground to the beam's rope
FALL = 9   # ticks from there to the ground


def lamp():
    """A festival lamp the size of a man, on a rope from the beam HOOK above its mark. One rig for the five of the street
    and the one over the table. `rest`: down and dark; `rise`; `hang`: up and lit; `fall`: the cord is pulled; `gone`."""
    size, hang, beam = 2.6, 3.0, HOOK + 1.0  # the beam's underside

    def frame(bottom, tilt=0.0, lit=True, roped=True, scale=1.0):
        q, s = turn(2, tilt), size * scale
        def swing(y):
            v = rot(q, (0.0, y - beam, 0.0))
            return (v[0], v[1] + beam, v[2])
        top = bottom + size * 9 / 16
        rope, w = (beam - top, 1.0) if roped else (GONE, GONE)
        heart = s if lit else GONE
        return [pose(swing(bottom + s / 2), (s, s, s), q), pose(swing(top + rope / 2), (w, rope, w), q),
                pose(swing(bottom + s * 3.5 / 16), (heart * 0.3, heart * 0.36, heart * 0.3), q)]

    # it goes up by the winch's clicks: a pull, and a breath
    up = []
    for t in range(RISE + 1):
        k, f = divmod(t, 5)
        up.append(frame(hang * min(1.0, (k + min(1.0, f / 3)) / (RISE / 5)), 0.03 * math.sin(t * 0.8), lit=False))
    drop = [frame(max(0.0, hang * (1 - (t / FALL) ** 2)), roped=False) for t in range(FALL + 1)]
    save("lamp", ["lantern[hanging=false,waterlogged=false]", "iron_chain[axis=y,waterlogged=false]", "shroomlight"], {
        "rest": (20, False, [frame(0.0, lit=False, roped=False)]),
        "rise": (1, False, up),
        "hang": (4, True, [frame(hang, 0.05 * math.sin(2 * math.pi * i / 16)) for i in range(16)]),
        "fall": (1, False, drop + [drop[-1], frame(0.0, roped=False, scale=GONE)]),
        "gone": (1, False, [frame(0.0, roped=False, scale=GONE)])})


# --- the casks -----------------------------------------------------------------

RADIUS = 0.75
SPEED = 0.26     # blocks a tick, up the hill
PULL = {1: 347, 2: 351, 3: 349, 4: 283, 5: 284, 6: 285}  # cask: the row it is heaved off at


def up_the_hill(n):
    """The cask's middle, tick by tick, from the foot of its pull to where it stands: `[(y, z)]`."""
    z0, z1 = PULL[n] + 0.5, CASKS[n][1] + 0.5
    count = math.ceil((z0 - z1) / SPEED)
    out = []
    for t in range(count + 1):
        z = z0 + (z1 - z0) * t / count
        # over an edge the round of it climbs before its middle is there
        lift = max(walk(int(z + dz)) + math.sqrt(max(0.0, RADIUS ** 2 - dz ** 2)) for dz in (-0.7, -0.5, -0.25, 0, 0.25, 0.5, 0.7))
        out.append((lift, z))
    return out


def run_of(n):
    return "low" if n <= 3 else "high"


def down_the_hill(n):
    """Let go: the cask's middle, tick by tick, out into its lane and down the steps, `[(x, y, z)]`. It is out before it comes to the one
    that may still lie below it: any of them can go first."""
    x0, z0 = CASKS[n][0] + 0.5, CASKS[n][1] + 0.5
    x1, end = LANES[n] + 0.5, ROLLS[run_of(n)][-1] + 1.5
    out, z, v, y, vy = [], z0, 0.08, walk(int(z0)) + RADIUS, 0.0
    while z < end:
        out.append((x0 + (x1 - x0) * min(1.0, (z - z0) / 2.0), y, z))
        v = min(0.72, v + 0.045)
        z += v
        floor = walk(int(z)) + RADIUS
        vy -= 0.08
        y += vy
        if y <= floor:
            y, vy = floor, (-0.3 * vy if vy < -0.2 else 0.0)
    return out


def blows(n):
    """`[(tick, mark)]`: when the cask passes each mark of its run."""
    path = down_the_hill(n)
    return [(next(t for t, p in enumerate(path) if p[2] >= z), "roll-%s-%d" % (run_of(n), k))
            for k, z in enumerate(ROLLS[run_of(n)])]


def cask(n):
    """A long cask, three barrels end to end. `rest` is where it stands at the top. `up` rolls it there; `teeter` rocks it
    there till it is wedged; both on the rope that hauls it; `slip` takes it back to the foot; `foot` leaves it there; `roll` is the night's, down the street."""
    x0, z0 = CASKS[n]
    y0 = walk(z0)
    d = 2 * RADIUS

    near, far = POSTS[run_of(n)]
    first = n in (2, 5)
    top = lambda post: (post[0] + 0.5, walk(post[1]) + POST_HEIGHT + 0.06, post[1] + 0.5)
    (wx, wy, wz), *_ = MARKS["street-5" if n <= 3 else "street-2"]["heave-1" if n <= 3 else "heave-2"]
    # from post to post over everybody's heads, and down to the winch
    over = [(top(near), (wx + 0.5, wy + 0.8, wz + 0.5)), (top(near), top(far) if not first else top(near))]

    def line(a, b, on):
        """A taut rope from `a` to `b`, in the world's own cells."""
        a, b = ([p - o for p, o in zip(v, (x0 + 0.5, y0, z0 + 0.5))] for v in (a, b))
        run = [q - p for p, q in zip(a, b)]
        flat = math.hypot(run[0], run[2])
        thick = 0.09 if on and flat > 0.01 else GONE
        return pose([(p + q) / 2 for p, q in zip(a, b)], (thick, thick, math.hypot(flat, run[1]) if thick > GONE else GONE),
                    mul(turn(1, math.atan2(run[0], run[2])), turn(0, -math.atan2(run[1], flat))))

    def frame(y, z, scale=1.0, x=0.0, roped=False):
        q = turn(0, (z - z0 - 0.5) / RADIUS)
        hub = (x0 + 0.5 + (1.56 if first else -1.56), y, z)  # the pin at its end, on the post's side
        return ([pose((x + i - 1.0, y - y0, z - z0 - 0.5), (scale, d * scale, d * scale), q) for i in range(3)]
                + [line(a, b, roped) for a, b in [(top(near if first else far), hub), *over]])

    path = up_the_hill(n)
    end = path[-1]
    teeter = [frame(end[0], end[1] - 0.12 * (1 - math.cos(2 * math.pi * i / 20)), roped=True) for i in range(20)]
    back = path[::-1]
    slip = [frame(*back[min(len(back) - 1, int(0.02 * t * t))], roped=True) for t in range(int(math.sqrt(len(back) / 0.02)) + 2)]
    roll = [frame(y, z, 1.0, x - x0 - 0.5) for x, y, z in down_the_hill(n)]
    x, y, z = down_the_hill(n)[-1]
    roll.append(frame(y, z, GONE, x - x0 - 0.5))
    save("cask-%d" % n, ["barrel[facing=west,open=false]", "barrel[facing=west,open=false]", "barrel[facing=east,open=false]"] + ["brown_wool"] * 3, {
        "rest": (20, False, [frame(*end)]), "up": (1, False, [frame(*p, roped=True) for p in path]), "teeter": (2, True, teeter),
        "slip": (1, False, slip), "foot": (20, False, [frame(*path[0], roped=first)]), "roll": (1, False, roll),
        "gone": (1, False, [frame(*end, scale=GONE)])})
    return {"up": len(path), "slip": len(slip), "roll": len(roll)}


def lever():
    """A heaving pole as long as a man, one end under the barrel. `rest`: it leans there; `heave`: a shoulder goes down on it, and it comes up again."""
    at = lambda a: [pose((0, 0.42, 0.05), (0.15, 0.15, 1.7), turn(0, -a)), pose((0, 0.42 + 0.78 * math.sin(a), 0.05 + 0.78 * math.cos(a)), (0.19, 0.19, 0.12), turn(0, -a))]
    push = [0.5 - 0.62 * math.sin(math.pi * min(1.0, t / 24)) ** 0.7 for t in range(25)]
    save("lever", ["stripped_spruce_log[axis=z]", "iron_block"], {"rest": (20, False, [at(0.5)]), "heave": (1, False, [at(a) for a in push])})


# --- the dishes ------------------------------------------------------------------

def plate(d):
    return [("smooth_quartz", (0, 0.03, 0), (d, 0.06, d * 0.72)), ("smooth_quartz", (0, 0.03, 0), (d * 0.72, 0.06, d)),
            ("white_concrete", (0, 0.075, 0), (d * 0.8, 0.05, d * 0.8), turn(1, math.pi / 4))]


def chicken():
    out = plate(1.0) + [("orange_terracotta", (0, 0.30, 0), (0.46, 0.36, 0.60)), ("terracotta", (0, 0.45, 0.02), (0.36, 0.14, 0.46))]
    for s in (-1, 1):
        out += [("orange_terracotta", (s * 0.27, 0.27, -0.08), (0.14, 0.2, 0.32), turn(0, 0.3)),
                ("honeycomb_block", (s * 0.19, 0.33, 0.33), (0.17, 0.19, 0.28), turn(0, -0.5)),
                ("bone_block[axis=y]", (s * 0.19, 0.45, 0.50), (0.07, 0.07, 0.2), turn(0, -0.5)),
                ("moss_block", (s * 0.36, 0.14, 0.24), (0.15,) * 3, turn(1, 0.5))]
    return out


def stew():
    out = [("cauldron", (0, 0.28, 0), (0.62, 0.56, 0.62)), ("brown_concrete_powder", (0, 0.44, 0), (0.50, 0.06, 0.50))]
    for t in range(6):
        a = t * 1.05
        out.append((("white_concrete_powder", "orange_concrete", "white_concrete_powder")[t % 3],
                    (0.14 * math.sin(a), 0.50, 0.14 * math.cos(a)), (0.13,) * 3, mul(turn(1, a), turn(0, 0.4))))
    return out + [("moss_block", (0, 0.56, 0), (0.08, 0.05, 0.08), turn(1, 0.6))]


def cakes():
    out = plate(0.92)
    for t, (x, y, z) in enumerate(((-0.17, 0.17, -0.12), (0.17, 0.17, -0.12), (0, 0.17, 0.2), (0.0, 0.33, 0.0))):
        out += [("orange_concrete_powder", (x, y, z), (0.30, 0.13, 0.30), turn(1, 0.4 * t)),
                ("honeycomb_block", (x, y + 0.075, z), (0.24, 0.03, 0.24), turn(1, 0.4 * t + 0.78))]
    return out


DISHES = {"chicken": chicken, "stew": stew, "cakes": cakes}


def dish(name):
    parts = DISHES[name]()
    save("dish-" + name, [p[0] for p in parts], {
        "rest": (20, False, [[pose(*p[1:]) for p in parts]]),
        "gone": (1, False, [[pose(p[1], (GONE,) * 3) for p in parts]])})


# --- the lighthouse's beam ---------------------------------------------------------

SWEEP = 160  # ticks a turn


def beam():
    """One long light, `turn`ing for ever: five sheets of glass through one line, each painted with light that thins to nothing
    (hides.light). None of them lies flat or stands upright, so no edge shows as a line from below."""
    height, start, length, wide, sheets = 1.6, 1.2, 84.0, 28.0, 5

    def frame(a, on=1.0):
        return [pose([x + y for x, y in zip(rot(turn(1, a), (0.0, 0.0, start + length / 2)), (0.0, height, 0.0))],
                     (wide * on, length * on, 0.01 * on),
                     mul(mul(turn(1, a), turn(2, math.pi * (i + 0.5) / sheets + 0.12)), turn(0, math.pi / 2))) for i in range(sheets)]

    save("beam", ["magenta_stained_glass"] * sheets, {
        "gone": (1, False, [frame(0.0, 0.0)]),
        "turn": (2, True, [frame(2 * math.pi * i / (SWEEP // 2)) for i in range(SWEEP // 2)])})


def write():
    """Every rig; answers how many ticks each cask's clips take."""
    lamp()
    beam()
    lever()
    for n in DISHES:
        dish(n)
    return {n: cask(n) for n in CASKS}


TICKS = write()
