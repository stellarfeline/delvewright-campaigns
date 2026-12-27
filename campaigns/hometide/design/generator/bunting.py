"""The festival's bunting: cords of small flags from house to house. By day they hang in a shallow bow (`up`); when the
town falls each has parted, and what is left hangs straight down from either end with the colour gone out of it (`torn`).

A cord is a rig of its own, tied by the world's own cells and placed from a station near it."""
import math
from cells import h
from dsl import NAME
from marks import MARKS
from rigs import GONE, mul, pose, save, turn

DAY = ("red_wool", "yellow_wool", "light_blue_wool", "white_wool", "lime_wool", "orange_wool")
NIGHT = ("brown_wool", "gray_wool", "light_gray_wool", "mud")
# cord: (station, where each end is tied, how far it sags, the lowest row its torn ends may reach)
CORDS = {
    "inn-north": ("table", (116.0, 92.4, 235.5), (105.1, 88.7, 234.5), 1.0, 84),
    "inn-south": ("table", (116.0, 92.4, 245.5), (105.1, 88.7, 243.5), 1.0, 84),
    "stage": ("table", (125.0, 92.4, 235.5), (136.5, 91.6, 230.5), 1.2, 84),
    "church": ("table", (125.0, 92.4, 245.5), (136.5, 91.6, 250.5), 1.2, 84),
    "bakery": ("table", (116.0, 92.4, 245.5), (112.5, 89.6, 264.0), 1.5, 84),
    "apothecary": ("table", (125.0, 92.4, 245.5), (131.5, 90.6, 264.0), 1.5, 84),
    "top-street": ("walk-1", (117.0, 90.4, 269.5), (128.0, 90.2, 269.5), 1.0, 82),
    "second-street": ("heave-2", (114.0, 85.7, 289.5), (128.0, 87.7, 289.5), 0.6, 80),
    "sixth-street": ("lamp-4", (117.0, 77.6, 376.5), (130.0, 78.6, 376.5), 0.8, 72),
    "seventh-street": ("fire-street", (117.0, 77.6, 399.5), (130.0, 75.8, 399.5), 0.7, 70),
    "quay": ("lamp-2", (120.9, 72.4, 467.5), (133.5, 72.4, 463.5), 1.0, 64),
    "quay-east": ("lamp-1", (133.5, 72.4, 463.5), (142.5, 70.6, 458.5), 0.8, 64),
    "quay-west": ("lamp-2", (118.9, 72.4, 464.5), (99.5, 70.6, 458.5), 1.5, 64),
    "slip": ("lamp-2", (109.9, 68.5, 470.5), (130.1, 68.5, 470.5), 1.0, 64),
    "castle-1": ("fire-castle", (190.5, 175.0, 129.7), (207.0, 175.0, 129.7), 2.0, 164),
    "castle-2": ("fire-castle", (207.0, 175.0, 129.7), (223.5, 175.0, 129.7), 2.0, 164),
    "castle-3": ("yard-back", (223.5, 175.0, 129.7), (240.0, 175.0, 129.7), 2.0, 164),
    "castle-west": ("fire-castle", (184.3, 175.0, 95.0), (184.3, 175.0, 120.0), 3.0, 164)}
STEP = 1.05  # a flag to so many blocks


def place(name):
    for stations in MARKS.values():
        if name in stations:
            return stations[name][0]
    raise KeyError(name)


def cord(n, station, a, b, sag, low):
    ox, oy, oz = place(station)
    long = math.dist(a, b)
    face = math.atan2(-(b[2] - a[2]), b[0] - a[0])  # the way the cord runs, about the upright
    flags, links = max(3, round(long / STEP)), max(4, round(long / 2.2))
    parted = 0.3 + 0.4 * h(71, n)

    def rel(p):
        return (p[0] - ox - 0.5, p[1] - oy, p[2] - oz - 0.5)

    def up(t):
        return tuple(p + (q - p) * t for p, q in zip(a, b))[0], a[1] + (b[1] - a[1]) * t - 4 * sag * t * (1 - t), a[2] + (b[2] - a[2]) * t

    def torn(t):
        """Down from the end it still hangs by, and what would lie on the ground has long gone."""
        end, s = (a, t) if t < parted else (b, 1 - t)
        y = end[1] - s * long
        return (end[0], y, end[2]) if y > low + 0.6 else None

    def flag(p, i, down, size=0.44):
        if p is None:
            return pose((0, 1, 0), (GONE,) * 3)
        q = mul(turn(1, face + (1.1 * (h(72, n, i) - 0.5) if down else 0)), mul(turn(0, 0.12 if i % 2 else -0.10), turn(2, math.pi / 4)))
        x, y, z = rel(p)
        return pose((x, y - 0.24, z), (size, size, 0.05), q)

    def link(i, at):
        p, q = at(i / links), at((i + 1) / links)
        if p is None or q is None or (at is torn) and (i / links < parted) != ((i + 1) / links < parted):
            return pose((0, 1, 0), (GONE,) * 3)
        d = [v - u for u, v in zip(p, q)]
        flat = math.hypot(d[0], d[2])
        spin = mul(turn(1, math.atan2(-d[2], d[0]) if flat > 1e-6 else 0.0), turn(2, math.atan2(d[1], flat)))
        return pose(rel([(u + v) / 2 for u, v in zip(p, q)]), (math.dist(p, q) + 0.03, 0.05, 0.05), spin)

    t = [(i + 0.5) / flags for i in range(flags)]
    left = [i for i in range(flags) if torn(t[i]) and h(73, n, i) < 0.7]
    blocks = (["spruce_planks"] * links + [DAY[(i + n) % len(DAY)] for i in range(flags)]
              + [NIGHT[int(h(74, n, i) * len(NIGHT))] for i in left])
    none = pose((0, 1, 0), (GONE,) * 3)
    return blocks, {
        "up": (20, False, [[link(i, up) for i in range(links)] + [flag(up(v), i, False) for i, v in enumerate(t)] + [none] * len(left)]),
        "torn": (20, False, [[link(i, torn) for i in range(links)] + [none] * flags + [flag(torn(t[i]), i, True, 0.38) for i in left]])}


def write():
    for n, (name, row) in enumerate(CORDS.items()):
        save("bunting-" + name, *cord(n, *row))


def assemblies():
    write()
    return [{"id": "assembly/bunting-" + name, "rig": "rig/%s-bunting-%s" % (NAME, name), "at": {"anchor": "anchor/" + station},
             "facing": "south", "initial": "up", "seen_from": 96} for name, (station, *_) in CORDS.items()]
