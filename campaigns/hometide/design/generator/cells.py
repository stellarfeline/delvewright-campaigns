"""The written town as cells: read from `design/source/`, changed in layers, written out as the pieces a batch stamps.

`design/source/<box>.cells` is a box of the festival's written world (`cut.py`): a palette and one index a cell, deflated.
Every random choice is a hash of the cell, so one source gives one set of bytes."""
import array, json, os, zlib
import nbt
from dsl import CAMPAIGN, NAME, PREFABS

SOURCE = os.path.join(CAMPAIGN, "design", "source")
AIR = "air"
DATA_VERSION = 4671
MARK = "pink_glazed_terracotta[facing=north]"  # stands for air in a stamped piece, and is carved out after it
TILE = 48
M = (1 << 64) - 1


def h(tag, *k):
    """A number in 0..1 from a tag and whole numbers."""
    x = tag * 0x9E3779B97F4A7C15 & M
    for v in k:
        x = (x ^ (v & M)) * 0xBF58476D1CE4E5B9 & M
        x ^= x >> 29
        x = x * 0x94D049BB133111EB & M
        x ^= x >> 32
    return (x >> 11) / (1 << 53)


def smooth(tag, u, v, scale):
    """Value noise in 0..1, `scale` cells to a lattice step."""
    i, f = divmod(u / scale, 1)
    j, g = divmod(v / scale, 1)
    i, j = int(i), int(j)
    f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g)
    return ((h(tag, i, j) * (1 - f) + h(tag, i + 1, j) * f) * (1 - g)
            + (h(tag, i, j + 1) * (1 - f) + h(tag, i + 1, j + 1) * f) * g)


def pick(r, *weighted):
    """`(weight, value)` pairs; `r` in 0..1."""
    r *= sum(w for w, _ in weighted)
    for w, v in weighted:
        r -= w
        if r < 0:
            return v
    return weighted[-1][1]


def split(state):
    name, _, props = state.partition("[")
    return name, "[" + props if props else ""


class Box:
    """One box of the world. A cell reads through the layers laid over it, the last first."""

    def __init__(self, name):
        with open(os.path.join(SOURCE, name + ".cells"), "rb") as f:
            head, _, body = f.read().partition(b"\n")
        head = json.loads(head)
        self.name, self.lo, self.size, self.palette = name, head["lo"], head["size"], head["palette"]
        self.a = array.array("H", zlib.decompress(body))
        self.layers = [{}]
        self.owed = []  # for each layer over the first, the cells it lays though they read the same

    def layer(self):
        self.layers.append({})
        self.owed.append(set())

    def flatten(self):
        """The last layer laid into the one under it."""
        top, owed = self.layers.pop(), self.owed.pop()
        self.layers[-1].update(top)
        self.owed[-1] |= owed

    def again(self, x0, y0, z0, x1, y1, z1):
        """Lays this ground once more as it is: the plan no longer draws it, since what stood under it is gone."""
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    if self.get(x, y, z) != AIR:
                        self.put(x, y, z, self.get(x, y, z))
                        self.owed[-1].add((x, y, z))

    def holds(self, x, y, z):
        return all(0 <= c - l < s for c, l, s in zip((x, y, z), self.lo, self.size))

    def get(self, x, y, z):
        for layer in reversed(self.layers):
            if (x, y, z) in layer:
                return layer[(x, y, z)]
        i, j, k = x - self.lo[0], y - self.lo[1], z - self.lo[2]
        if not (0 <= i < self.size[0] and 0 <= j < self.size[1] and 0 <= k < self.size[2]):
            return AIR
        return self.palette[self.a[(i * self.size[1] + j) * self.size[2] + k]]

    def put(self, x, y, z, state):
        assert self.holds(x, y, z), (self.name, x, y, z, state)
        self.layers[-1][(x, y, z)] = state

    def fill(self, x0, y0, z0, x1, y1, z1, state):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    self.put(x, y, z, state)

    def cells(self):
        """Every cell of the box that is not air, as it reads now."""
        X, Y, Z = self.size
        x0, y0, z0 = self.lo
        full = [n != AIR for n in self.palette]
        for i, v in enumerate(self.a):
            if full[v]:
                yz = i % (Y * Z)
                c = (x0 + i // (Y * Z), y0 + yz // Z, z0 + yz % Z)
                s = self.get(*c)
                if s != AIR:
                    yield c, s
        seen = set()
        for layer in self.layers:
            for c in layer:
                if c not in seen:
                    seen.add(c)
                    i = ((c[0] - x0) * Y + c[1] - y0) * Z + c[2] - z0
                    if not full[self.a[i]] and self.get(*c) != AIR:
                        yield c, self.get(*c)

    def changed(self):
        """The last layer, without the cells it leaves as they were."""
        top = self.layers.pop()
        out = {c: s for c, s in top.items() if s != self.get(*c) or c in self.owed[-1]}
        self.layers.append(top)
        return out


def solid(state):
    """Whether a body cannot pass and something can stand on it: a plain full block, near enough."""
    n = state.partition("[")[0]
    if n in (AIR, "water", "cobweb", "light", "short_grass", "fern", "snow", "vine", "ladder", "tripwire"):
        return False
    return not any(k in n for k in THIN)


THIN = ("lantern", "torch", "candle", "carpet", "_sign", "banner", "button", "pressure_plate", "tulip", "flower", "poppy",
        "dandelion", "allium", "daisy", "bluet", "orchid", "lily", "lilac", "rose", "bush", "grass_", "petals", "fan", "roots",
        "litter", "lichen", "moss_carpet", "hanging_moss", "pickle", "chain", "rail", "lever", "sugar_cane", "sapling",
        "potted", "rod", "door", "gate", "dead_", "pot", "coral")
THIN_BUT = ("grass_block", "coral_block")


def write_pieces(stem, cells, note, box=None):
    """Write `cells` (`{world cell: state}`) as pieces of at most one template each: `[(prefab id, low corner)]`."""
    tiles = {}
    for (x, y, z), s in cells.items():
        tiles.setdefault((x // TILE, y // TILE, z // TILE), {})[(x, y, z)] = s
    out = []
    for n, key in enumerate(sorted(tiles)):
        t = tiles[key]
        lo = [min(c[i] for c in t) for i in range(3)]
        size = [max(c[i] for c in t) - lo[i] + 1 for i in range(3)]
        name = "%s-%s-%d" % (NAME, stem, n + 1)
        nbt.write(os.path.join(PREFABS, name + ".nbt"), nbt.template(size, {
            tuple(a - b for a, b in zip(c, lo)): ("minecraft:" + (MARK if s == AIR else s), None) for c, s in t.items()},
            DATA_VERSION))
        doc = {"prefab_id": "prefab/" + name, "anchors": {}, "connectors": [],
               "structure": {"file": name + ".nbt", "id": name, "size": size, "data_version": DATA_VERSION,
                             "generator": "campaigns/%s/design/generator/make_town.py" % NAME},
               "lighting": {"profile": "dark", "measured_min_light": 0, "measured": "", "method": "not a place: " + note},
               "license": {"source": "original", "spdx": "GPL-3.0-or-later",
                           "note": "Original Delvewright project asset: " + note + " No third-party material.",
                           "provenance": "Written by campaigns/%s/design/generator/make_town.py from design/source; every "
                                         "choice is a hash of the cell." % NAME}}
        with open(os.path.join(PREFABS, name + ".json"), "w") as f:
            json.dump(doc, f, indent=2, sort_keys=True)
            f.write("\n")
        out.append({"prefab": "prefab/" + name, "lo": lo, "hi": [a + b - 1 for a, b in zip(lo, size)],
                    "carves": any(s == AIR for s in t.values())})
    return out


def batch(id, pieces, anchor, cell, note, by_effect=False):
    """The edit batch that stamps them, from `anchor` at world cell `cell`."""
    frame = {"kind": "anchor-relative", "anchor": "anchor/" + anchor}
    edits = []
    for n, p in enumerate(pieces):
        lo, hi = ([a - b for a, b in zip(p[k], cell)] for k in ("lo", "hi"))
        edits.append({"verb": "fragment", "prefab": p["prefab"], "frame": frame, "at": lo})
        if p["carves"]:
            edits += [{"verb": "select", "name": "region/all-%d" % n, "shape": {"kind": "box", "frame": frame, "min": lo, "max": hi}},
                      {"verb": "select", "name": "region/air-%d" % n, "shape": {
                          "kind": "palette-match", "within": "region/all-%d" % n, "blocks": ["minecraft:" + split(MARK)[0]]}},
                      {"verb": "carve", "region": "region/air-%d" % n}]
    return {"id": "batch/" + id, "area": "area/site", "note": note, "edits": edits, **({"applied": "by-effect"} if by_effect else {})}
