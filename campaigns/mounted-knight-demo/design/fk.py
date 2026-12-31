"""Where the game draws an armour stand's hand and the thing in it, so that a blow lands where the weapon is seen.

Coordinates given back are the stand's own: (left, up, ahead) from its feet, in blocks, as `^ ^ ^` takes them.
The order of turns is the client's for an armour stand's arm."""
import math


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def chain(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = mul(out, m)
    return out


def move(x, y, z):
    return [[1, 0, 0, x], [0, 1, 0, y], [0, 0, 1, z], [0, 0, 0, 1]]


def grow(x, y, z):
    return [[x, 0, 0, 0], [0, y, 0, 0], [0, 0, z, 0], [0, 0, 0, 1]]


def turn(axis, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    i, j = {"x": (1, 2), "y": (2, 0), "z": (0, 1)}[axis]
    m = [[float(a == b) for b in range(4)] for a in range(4)]
    m[i][i] = m[j][j] = c
    m[i][j], m[j][i] = -s, s
    return m


HAND = 9 / 16
SHOULDER = {"r": (-5 / 16, 2 / 16, 0), "l": (5 / 16, 2 / 16, 0)}


def arm(euler, side="r"):
    x, y, z = euler
    return chain(move(*SHOULDER[side]), turn("z", z), turn("y", y), turn("x", x))


def at(m, p):
    v = [sum(m[i][k] * (*p, 1)[k] for k in range(4)) for i in range(3)]
    return v[0], 1.501 - v[1], -v[2]


def ray(bearing, height):
    """A direction as (left, up, ahead): `bearing` degrees to his right of straight ahead, `height` degrees above level."""
    b, h = math.radians(bearing), math.radians(height)
    return -math.sin(b) * math.cos(h), math.sin(h), math.cos(b) * math.cos(h)


def limb(d):
    """The turns that lay a limb, which hangs straight down at rest, along `d`."""
    x, y, z = d[0], -d[1], -d[2]
    bend = -math.acos(max(-1, min(1, y)))
    s = math.sin(bend)
    return (math.degrees(bend), math.degrees(math.atan2(x / s, z / s)) if abs(s) > 1e-4 else 0.0, 0.0)


def hand(euler, side="r"):
    return at(arm(euler, side), (0, HAND, 0))


def norm(v):
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)


def cross(a, b):
    return a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]


def lay(d):
    """The turn, as a quaternion, that lays the drawn weapon (its picture runs corner to corner, butt low, point high) along `d`, blade upright."""
    side = cross(d, (0, 1, 0))
    side = norm(side) if sum(c * c for c in side) > 1e-6 else (1.0, 0.0, 0.0)
    u, n = norm((1, 1, 0)), (0, 0, 1)
    w, t = cross(n, u), cross(side, d)
    m = [[d[i] * u[j] + side[i] * n[j] + t[i] * w[j] for j in range(3)] for i in range(3)]
    q = [math.sqrt(max(0, 1 + s0 * m[0][0] + s1 * m[1][1] + s2 * m[2][2])) / 2 for s0, s1, s2 in ((1, -1, -1), (-1, 1, -1), (-1, -1, 1), (1, 1, 1))]
    k = max(range(4), key=lambda i: q[i])
    f = 1 / (4 * q[k])
    if k == 3:
        q = [(m[2][1] - m[1][2]) * f, (m[0][2] - m[2][0]) * f, (m[1][0] - m[0][1]) * f, q[3]]
    elif k == 0:
        q = [q[0], (m[0][1] + m[1][0]) * f, (m[0][2] + m[2][0]) * f, (m[2][1] - m[1][2]) * f]
    elif k == 1:
        q = [(m[0][1] + m[1][0]) * f, q[1], (m[1][2] + m[2][1]) * f, (m[0][2] - m[2][0]) * f]
    else:
        q = [(m[0][2] + m[2][0]) * f, (m[1][2] + m[2][1]) * f, q[2], (m[1][0] - m[0][1]) * f]
    return q
