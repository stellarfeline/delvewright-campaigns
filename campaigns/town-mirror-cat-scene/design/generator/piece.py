"""The square, in ruin and laid for dinner: the one piece of this level.

`design/source/square.nbt` is the festival's own square, cell for cell. It is
ruined by rule (colour and flowers go, lanterns are dead, glass is out, plaster
is off to the mud, roofs have holes), its middle is cleared, and the long table
is set down with its lamps. Every choice is a hash of the cell.
"""
import hashlib, json, os
import nbt
from place import *

AIR = ("minecraft:air", None)
TILE = 48


def h(*k):
    return int.from_bytes(hashlib.blake2b(repr(k).encode(), digest_size=6).digest(), "big") / 2 ** 48


def smooth(tag, u, v, scale):
    """Value noise in 0..1, `scale` cells to a lattice step."""
    a, b = u / scale, v / scale
    i, j = int(a // 1), int(b // 1)
    f, g = a - i, b - j
    f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g)
    p = [[h(tag, i + m, j + n) for n in (0, 1)] for m in (0, 1)]
    return (p[0][0] * (1 - f) + p[1][0] * f) * (1 - g) + (p[0][1] * (1 - f) + p[1][1] * f) * g


GONE = {"poppy", "dandelion", "allium", "cornflower", "oxeye_daisy", "white_tulip", "azure_bluet", "blue_orchid",
        "lily_of_the_valley", "white_candle", "green_candle", "hay_block", "white_carpet", "flower_pot",
        "dark_oak_pressure_plate", "oak_leaves", "azalea_leaves", "flowering_azalea_leaves", "birch_leaves",
        "spruce_leaves", "lilac", "rose_bush", "campfire", "lectern", "chest", "water", "water_cauldron", "barrel",
        "light_blue_wool", "green_wool", "lime_wool", "white_wool", "light_gray_wool", "leaf_litter", "sea_lantern",
        "sweet_berry_bush", "lightning_rod", "bell", "composter", "short_grass", "fern", "crafting_table",
        "red_wool", "cyan_wool", "blue_wool", "melon", "lantern"}
SWAP = {"grass_block": ("mud", "coarse_dirt", "coarse_dirt", "podzol"), "dirt_path": ("mud", "coarse_dirt"),
        "stone_bricks": ("stone_bricks", "cracked_stone_bricks", "mossy_stone_bricks"),
        "tuff_bricks": ("tuff_bricks", "tuff_bricks", "tuff_bricks", "tuff", "mossy_stone_bricks"),
        "cobblestone": ("cobblestone", "cobblestone", "mossy_cobblestone", "cobbled_deepslate"),
        "white_terracotta": ("packed_mud", "light_gray_terracotta", "mud_bricks"),
        "smooth_sandstone": ("mud_bricks", "packed_mud", "tuff"),
        "spruce_planks": ("spruce_planks", "dark_oak_planks", "air"),
        "oak_planks": ("spruce_planks", "dark_oak_planks", "air"),
        "bookshelf": ("bookshelf", "air")}


def ruined(cells):
    out = {}
    for (x, y, z), (state, _) in cells.items():
        name, _, props = state.removeprefix("minecraft:").partition("[")
        wx, wy, wz = ORG[0] + x, ORG[1] + y, ORG[2] + z
        r = h("cell", wx, wy, wz)
        if name in GONE or name.startswith("potted_") or name.endswith(("_door", "_sign", "_banner", "_head")):
            continue
        if "glass" in name:
            if r < 0.8:
                continue
            name = "cobweb"
        elif name in SWAP:
            name = SWAP[name][int(r * len(SWAP[name]))]
            if name == "air":
                continue
            props = ""
        elif name.startswith("deepslate_tile") and smooth("roof", wx + 2 * wy, wz, 3.0) > 0.70:
            continue
        elif name in ("gravel",):
            name = "tuff"
        out[(x, y, z)] = ("minecraft:" + name + ("[" + props if props else ""), None)
    return out


class Square:
    def __init__(self):
        self.at = ruined(nbt.cells(nbt.read(os.path.join(CAMPAIGN, "design", "source", "square.nbt"))))

    def put(self, x, y, z, block):
        c = (x - ORG[0], y - ORG[1], z - ORG[2])
        assert all(0 <= a < s for a, s in zip(c, SIZE)), (x, y, z)
        if block == "air":
            self.at.pop(c, None)
        else:
            self.at[c] = ("minecraft:" + block, None)

    def get(self, x, y, z):
        return self.at.get((x - ORG[0], y - ORG[1], z - ORG[2]), AIR)[0]

    def fill(self, x0, y0, z0, x1, y1, z1, block):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    self.put(x, y, z, block)


POST = "stripped_dark_oak_log[axis=y]"


def set_table(w):
    # the middle of the square is cleared to its paving
    w.fill(109, WALK, 230, 147, WALK + 30, 253, "air")
    for x in range(109, 148):
        for z in range(230, 254):
            if w.get(x, WALK - 1, z) in ("minecraft:air", "minecraft:water"):
                w.put(x, WALK - 1, z, "cobblestone")
            r = h("silt", x, z)
            if smooth("puddle", x, z, 4.0) > 0.68:
                w.put(x, WALK - 1, z, "mud" if r < 0.6 else "packed_mud")
    x0, x1, z0, z1 = TABLE
    # the table: a white cloth to the ground, a red runner down the middle
    w.fill(x0, WALK, z0, x1, WALK, z1, "white_wool")
    w.fill(x0, WALK, MID, x1, WALK, MID, "red_wool")
    # the four places in it: the party stands to the chin among the dishes
    for x in range(TRENCH[0], TRENCH[1] + 1):
        w.put(x, WALK, MID, "air")
        w.put(x, WALK - 1, MID, "dark_oak_slab[type=bottom,waterlogged=false]")
    # chairs
    for x, z in SEATS + [(CHAIR[0], CHAIR[2])]:
        w.put(x, WALK, z, "dark_oak_stairs[facing=%s,half=bottom,shape=straight,waterlogged=false]" %
              ("north" if z < MID else "south"))
    # the ropes across the table, post to post, two lamps on each: a lane of light up to the Guest
    for x in ROPES:
        for pz in (MID - 6, MID + 6):
            w.fill(x, WALK, pz, x, 92, pz, POST)
        w.fill(x, 92, MID - 5, x, 92, MID + 5, "iron_chain[axis=z,waterlogged=false]")
    for x, y, z in LAMPS:
        w.put(x, y, z, "ochre_froglight[axis=y]")
    for x, y, z in GLOW:
        w.put(x, y, z, "light[level=15,waterlogged=false]")


def under(w):
    x0, y0, z0, x1, y1, z1 = ROOM
    w.fill(x0, y0, z0, x1, y1, z1, "dark_oak_planks")
    w.fill(x0 + 1, y0 + 1, z0 + 1, x1 - 1, y1 - 1, z1 - 1, "air")
    w.fill(x0 + 1, y0, z0 + 1, x1 - 1, y0, z1 - 1, "spruce_planks")
    for x in (x0 + 1, x1 - 1):
        w.put(x, y0 + 1, z0 + 1, "lantern[hanging=false,waterlogged=false]")
        w.put(x, y0 + 1, z1 - 1, "lantern[hanging=false,waterlogged=false]")
    bx, by, bz = MARKS["bell"][0]
    w.put(bx, by - 1, bz, "stripped_dark_oak_log[axis=y]")
    dx, dy, dz = DARK
    w.fill(dx - 4, dy - 4, dz - 4, dx + 4, dy + 4, dz + 4, "black_concrete")
    w.fill(dx - 2, dy - 2, dz - 2, dx + 2, dy + 2, dz + 2, "air")


def fence(w):
    """Unseen walls round the level's edge: the ground stops there, and the town does not."""
    sx, sy, sz = SIZE
    for y in range(ORG[1], ORG[1] + sy):
        rim = [(ORG[0] + x, z) for x in range(sx) for z in (ORG[2], ORG[2] + sz - 1)]
        rim += [(x, ORG[2] + z) for z in range(sz) for x in (ORG[0], ORG[0] + sx - 1)]
        for x, z in rim:
            if w.get(x, y, z) == "minecraft:air":
                w.put(x, y, z, "barrier[waterlogged=false]")
    # and round the table's own ground: the party has nowhere else to be
    for y in range(WALK, WALK + 6):
        rim = [(x, z) for x in range(108, 149) for z in (229, 254)] + [(x, z) for z in range(229, 255) for x in (108, 148)]
        for x, z in rim:
            if w.get(x, y, z) == "minecraft:air":
                w.put(x, y, z, "barrier[waterlogged=false]")


def write():
    w = Square()
    set_table(w)
    under(w)
    fence(w)
    cells = {(x, y, z): w.at.get((x, y, z), AIR)
             for x in range(SIZE[0]) for y in range(SIZE[1]) for z in range(SIZE[2])}
    stem, parts = f"{NAME}-square", []
    n = [-(-s // TILE) for s in SIZE]
    for i in range(n[0]):
        for j in range(n[1]):
            for k in range(n[2]):
                o = (i * TILE, j * TILE, k * TILE)
                size = [min(TILE, s - a) for s, a in zip(SIZE, o)]
                got = {(x, y, z): cells[(x + o[0], y + o[1], z + o[2])]
                       for x in range(size[0]) for y in range(size[1]) for z in range(size[2])}
                t = f"{stem}.x{i}y{j}z{k}"
                nbt.write(os.path.join(PREFABS, t + ".nbt"), nbt.template(size, got, 4671))
                parts.append({"file": t + ".nbt", "id": t, "grid_index": [i, j, k], "offset": list(o), "size": size})
    doc = {"prefab_id": f"prefab/{stem}",
           "structure_set": {"base": stem, "data_version": 4671, "grid": n, "part_max": TILE, "generator": f"campaigns/{NAME}/design/generator/piece.py",
                             "parts": parts, "size": list(SIZE)},
           "anchors": {f"anchor/{a}": {"pos": [c - o for c, o in zip(cell, ORG)], "facing": f,
                                           **({"role": "entry"} if a == "start" else {})}
                       for a, (cell, f, _) in MARKS.items()},
           "shown_faces": ["down", "east", "north", "south", "west"],
           "connectors": [], "walk_y": WALK - ORG[1],
           "lighting": {"profile": "dark", "measured_min_light": 0, "measured": "",
                        "method": "a night square lit by the lamps over the table"},
           "license": {"source": "original", "spdx": "GPL-3.0-or-later",
                       "note": "Original Delvewright project asset: the festival's square, from the written world of "
                               "foot-of-the-mountain, ruined by rule. No third-party material.",
                       "provenance": f"Written by campaigns/{NAME}/design/generator/piece.py from "
                                     "design/source/square.nbt; every choice is a hash of the cell."}}
    with open(os.path.join(PREFABS, stem + ".json"), "w") as f:
        json.dump(doc, f, indent=2, sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    write()
