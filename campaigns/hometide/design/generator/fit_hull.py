"""Where the Guest is seen against where it is hit: `python3 fit_hull.py` measures `hull.FLESH`, `python3 fit_hull.py choose`
chooses it anew.

Lines of sight are drawn from all round, at a body's eye and higher, to the flesh of the drawn body in every posture its
functions give it (`guest.functions`), at what is really drawn there: each part a turned box. For each, how far the flesh
is, and how far the first thing that can be struck. A line that passes the flesh by more than 0.4 should strike nothing.
The fork, the knife, the fins and the lamp are not flesh. No random source but `SEED`."""
import functools
import math
import multiprocessing as mp
import random
import sys

import angler
import hull
from rigs import rot

SEED, LINES, BIG, SMALL, ROOM = "hull", 400, 4.4, 2.4, 28
GROUPS = ("body", "upper", "jaw", "eye", "lid", "pupil")
OWN = ((-1.05, 0, -1.05), (1.05, 6.825, 1.05))  # the body the game walks
# posture: (turn, pitch, lift, mouth open, how much of a fight it is)
POSES = {
    "walks": (0, -2, 0, 0, 2), "walks, high": (6, 1, .45, 0, 2), "walks, over": (4, 2, .25, 0, 2), "burnt": (0, -24, .2, 0, 1),
    "floored": (0, -76, 2.6, 0, 5), "gets up": (0, -30, .6, 0, 1), "eats": (0, 34, .4, 0, 1), "eats, up": (0, 26, .4, 0, 1), "listens": (0, -14, 0, 0, 1),
    "in the beam": (16, 6, 0, 0, 1), "means to bite": (0, -16, .5, 1, 1), "bites": (0, 18, .1, 0, 1), "means to sweep": (-38, 2, .2, 0, 1),
    "sweeps": (66, -2, .2, 0, 1), "rears": (0, -24, 1.8, 0, 1), "rears, high": (0, -32, 2.8, 0, 1), "slams": (0, 12, 0, 0, 1), "means a wave": (0, 24, .4, 0, 1),
    "sends it": (0, -20, .6, 0, 1)}


@functools.lru_cache(None)
def turned(yaw, pitch):
    a, b = math.radians(pitch), math.radians(-yaw)
    ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b)

    def f(v):
        x, y, z = v
        y, z = y * ca - z * sa, y * sa + z * ca
        return x * cb + z * sb, y, -x * sb + z * cb
    return f


def enters(o, d, lo, hi):
    """How far along the line it enters the box."""
    a, b = 0.0, 1e9
    for i in range(3):
        if abs(d[i]) < 1e-9:
            if not lo[i] < o[i] < hi[i]:
                return None
            continue
        t, u = sorted(((lo[i] - o[i]) / d[i], (hi[i] - o[i]) / d[i]))
        a, b = max(a, t), min(b, u)
        if a > b:
            return None
    return a


@functools.lru_cache(None)
def flesh(pose, yaw):
    """`[(corner, axes, size)]`."""
    turn, pitch, up, mouth, _ = POSES[pose]
    f, out = turned(yaw + turn, pitch), []
    for group, _, shut, wide in angler.walker():
        if group in GROUPS:
            p = wide if mouth else shut
            o = f(p["translation"])
            out.append(((o[0], o[1] + up, o[2]), [f(rot(p["left_rotation"], e)) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))], p["scale"]))
    return out


def seen(o, d, parts, fat=0.0):
    best = None
    for c, axes, s in parts:
        v = [a - b for a, b in zip(o, c)]
        dot = lambda w: [sum(a * b for a, b in zip(w, x)) for x in axes]
        t = enters(dot(v), dot(d), (-fat,) * 3, [w + fat for w in s])
        if t is not None and (best is None or t < best):
            best = t
    return best


def lines(pose):
    """`[(pose, yaw, from, way, how far the flesh is, whether it is near it, how far the ground is)]`"""
    r, out = random.Random(SEED + pose), []
    while len(out) < LINES:
        yaw = (17, 40, 63, 86)[len(out) % 4]
        parts = flesh(pose, yaw)
        c, axes, s = r.choice(parts)
        u = [r.random() * w for w in s]
        wide = 1.6 if len(out) % 3 == 0 else 0.2
        to = [c[i] + sum(axes[j][i] * u[j] for j in range(3)) + r.gauss(0, wide) for i in range(3)]
        way, off, eye = r.uniform(0, 2 * math.pi), r.uniform(1.5, 9), 1.62 if r.random() < 0.75 else r.uniform(0.6, 6)
        if to[1] < 0.05:
            continue
        o = (to[0] + off * math.cos(way), eye, to[2] + off * math.sin(way))
        d = [a - b for a, b in zip(to, o)]
        n = math.hypot(*d)
        d = [v / n for v in d]
        ground, t = o[1] / -d[1] if d[1] < 0 else 1e9, seen(o, d, parts)
        if t is not None and t < 0.3:
            continue  # from inside it
        t = None if t is None or t > ground else t
        out.append((pose, yaw, o, d, t, t is not None or seen(o, d, parts, 0.4) is not None, ground))
    return out


def struck(line, at, scale):
    pose, yaw, o, d, _, _, ground = line
    turn, pitch, up, *_ = POSES[pose]
    x, y, z = turned(yaw + turn, pitch)(at)
    w, h = 0.25 * scale, hull.HIGH / 2 * scale
    t = enters(o, d, (x - w, y + up - h, z - w), (x + w, y + up + h, z + w))
    return None if t is None or t > ground else t


def own(line):
    t = enters(line[2], line[3], *OWN)
    return None if t is None or t > line[6] else t


def nearer(a, b):
    return b if a is None else a if b is None else min(a, b)


def worth(line, h):
    t = line[4]
    if t is None:
        return 0.0 if h is None or line[5] else -0.8
    if h is None:
        return -1.0
    e = h - t
    return -0.6 if abs(e) >= 2 else 1.0 - (max(0, -e - 0.3) * 0.8 if e < 0 else max(0, e - 0.15) * 0.9)


def every(at):
    """What each line strikes of the bodies `[(at, scale)]`."""
    return [functools.reduce(nearer, (struck(r, *a) for a in at)) for r in LINE]


def total(first):
    return sum(POSES[r[0]][4] * worth(r, h) for r, h in zip(LINE, first))


def better(k):
    return total(map(nearer, SO_FAR, PLACES[k][1]))


def told(what, first):
    print("%-22s %6s %7s %10s %10s %10s | %s" % (what, "seen", "struck", "within 0.5", "mean, deep", "95 of 100", "passes by: struck"))
    for pose in (*POSES, "all"):
        rows = [(r, h) for r, h in zip(LINE, first) if pose in (r[0], "all")]
        aimed = [(r[4], h) for r, h in rows if r[4] is not None]
        deep = sorted(max(0, h - t) for t, h in aimed if h is not None)
        by = [h for r, h in rows if r[4] is None and not r[5]]
        print("  %-20s %6d %6.1f%% %9.1f%% %10.2f %10.2f | %d of %d" % (
            pose, len(aimed), 100 * len(deep) / len(aimed), 100 * sum(e <= 0.5 for e in deep) / len(aimed), sum(deep) / max(1, len(deep)),
            deep[int(0.95 * len(deep))], sum(h is not None for h in by), len(by)))


def choose():
    """The best place first, then the next beside it, until `ROOM` bodies; then each is taken out and placed again, twice."""
    global PLACES, SO_FAR
    c, reach, at = (0, 4.3, -2.5), (3.75, 3.6, 4.85), []
    for scale in (BIG, SMALL):
        for i in range(-9, 1):
            for j in range(-9, 10):
                for k in range(-11, 12):
                    p = (c[0] + i / 2, round(c[1] + j / 2, 1), c[2] + k / 2)
                    if sum(((a - b) / (r - scale * 0.2)) ** 2 for a, b, r in zip(p, c, reach)) <= 1:
                        at.append([(p, scale), ((-p[0], p[1], p[2]), scale)][:1 if p[0] == 0 else 2])
    at += [[((-2.0, y, 1.0), SMALL), ((2.0, y, 1.0), SMALL)] for y in (6.6, 7.0)]  # the eyes stand out of it
    with mp.Pool() as pool:
        PLACES = list(zip(at, pool.map(every, at)))
    chosen, alone = [], [own(r) for r in LINE]
    without = lambda j: functools.reduce(lambda h, k: list(map(nearer, h, PLACES[k][1])), (k for i, k in enumerate(chosen) if i != j), alone)
    count = lambda: sum(len(PLACES[k][0]) for k in chosen)

    def best(rest, room):
        global SO_FAR
        SO_FAR = rest
        ks = [k for k in range(len(PLACES)) if len(PLACES[k][0]) <= room]
        with mp.Pool() as pool:
            return max(((v - total(rest)) / len(PLACES[k][0]), k) for v, k in zip(pool.map(better, ks, 8), ks))
    while count() < ROOM:
        gain, k = best(without(-1), ROOM - count())
        if gain <= 0:
            break
        chosen.append(k)
    for _ in range(2):
        for j in range(len(chosen)):
            chosen[j] = best(without(j), ROOM - count() + len(PLACES[chosen[j]][0]))[1]
    return [a for k in chosen for a in PLACES[k][0]]


if __name__ == "__main__":
    with mp.Pool() as pool:
        LINE = [r for rows in pool.map(lines, POSES) for r in rows]
    alone = [own(r) for r in LINE]
    told("the body it walks on", alone)
    at = choose() if sys.argv[1:] == ["choose"] else hull.FLESH
    told("and %d on its flesh" % len(at), list(map(nearer, alone, every(at))))
    if sys.argv[1:]:
        print("\n".join(map(str, at)))
