"""The town drowned for three hundred years and stood up out of the sea again: every cell the night changes.

First the houses come down, each to its own broken line (`collapse.py`), with enough of each left standing that it is the
one the party passed that afternoon. What the sea did is laid over the rest by rule: plaster off to the mud behind it,
windows empty, cloth gone to one colour, silt on the paving and against the walls, weed under every eave, dead coral
where the flowers were. The light is part of
it: weak cold lights, in the old lanterns, in the pools and inside the houses, so that no street is black."""
import json, os
import pits
from cells import AIR, h, smooth, split, pick
from dress import TOWER, floor
from dsl import PREFABS
from collapse import CASTLE, CATHEDRAL, FESTIVAL, HOUSES as FALLEN, Collapse
from marks import LAMPS, MARKS, MEANWHILE, walk
from pieces import NEW, OLD, ORIGIN

SIDES = {"east": (1, 0), "west": (-1, 0), "south": (0, 1), "north": (0, -1)}
BACK = {"east": "west", "west": "east", "south": "north", "north": "south"}

STONE = {"stone_bricks", "cobblestone", "andesite", "polished_andesite", "stone", "mossy_cobblestone", "tuff_bricks",
         "cracked_stone_bricks", "mossy_stone_bricks", "polished_tuff", "tuff", "chiseled_tuff_bricks", "polished_deepslate"}
PLASTER = {"calcite", "white_terracotta", "smooth_sandstone", "white_concrete"}
FLOWERS = {"poppy", "dandelion", "allium", "cornflower", "oxeye_daisy", "red_tulip", "white_tulip", "pink_tulip",
           "orange_tulip", "azure_bluet", "blue_orchid", "lily_of_the_valley", "lilac", "rose_bush", "wildflowers",
           "pink_petals", "sweet_berry_bush", "peony", "sunflower"}
GRASSES = {"short_grass", "fern", "large_fern", "tall_grass", "leaf_litter", "bush"}
CLOTHS = {"red_wool": "brown_wool", "yellow_wool": "brown_wool", "light_blue_wool": "gray_wool", "blue_wool": "gray_wool",
          "white_wool": "light_gray_wool", "green_wool": "gray_wool", "lime_wool": "gray_wool", "light_gray_wool": "gray_wool",
          "brown_wool": "brown_wool", "cyan_wool": "gray_wool", "orange_wool": "brown_wool"}
GROUND = {"grass_block", "dirt_path", "coarse_dirt", "packed_mud", "rooted_dirt", "podzol", "gravel", "moss_block", "dirt"}
EARTH = {"grass_block", "dirt", "coarse_dirt", "rooted_dirt", "podzol", "moss_block", "pale_moss_block"}
CORAL = ("tube", "brain", "bubble", "fire", "horn")
DRY = "[waterlogged=false]"
PART = ("stairs", "slab", "fence", "wall", "pane", "leaves", "gate", "bars", "trapdoor", "_door", "bed", "cauldron", "anvil",
        "grindstone", "hopper", "composter", "chest", "lectern", "campfire", "bell", "path", "farmland", "roots")
THIN = {AIR, "water", "cobweb", "light", "vine", "glow_lichen", "ladder", "tripwire", "lever", "iron_chain", "lily_pad", "flower_pot",
        "cake", "scaffolding", "lightning_rod", "decorated_pot", "sugar_cane", "sea_pickle", "pale_hanging_moss",
        "pale_moss_carpet", "cave_vines", "cave_vines_plant", "moss_carpet", "dead_bush", "short_dry_grass", "tall_dry_grass", "hanging_roots", "kelp", "kelp_plant", "seagrass"}


def thin(state):
    """Something a body walks through, or that only hangs on something else."""
    n = split(state)[0]
    return (n in THIN or n in FLOWERS or n in GRASSES or n.startswith("potted_")
            or n.endswith(("lantern", "torch", "candle", "carpet", "_sign", "banner", "button", "pressure_plate", "_coral", "_fan")))


def full(state):
    """A whole block, near enough: something can hang on any side of it."""
    n = split(state)[0]
    return not thin(state) and not any(k in n for k in PART)


def keeps():
    """The cells the story stands something on: never built over, and what stands there is left alone."""
    out = set()
    for place, stations in MARKS.items():
        for name, (cell, _, _) in stations.items():
            if cell:
                out |= {cell, MEANWHILE.get(name, cell)}
    for place, org in SPOTS.items():
        with open(os.path.join(PREFABS, "%s-%s.json" % (NEW if place in ORIGIN else OLD, place))) as f:
            for a in json.load(f)["anchors"].values():
                if "pos" in a:
                    out.add(tuple(p + o for p, o in zip(a["pos"], org)))
    return out


SPOTS = dict(ORIGIN)
SPOTS.update({"bakery": (94, 81, 262), "apothecary": (127, 81, 262), "smithy": (92, 73, 350), "lighthouse": (186, 67, 468),
              "harbour": (152, 56, 457), "inn": (78, 83, 229), "street-2": (117, 79, 283), "street-3": (117, 77, 305),
              "street-9": (117, 65, 437)})
# the day's own work that is not the sea's to touch: the party's end of the long table, the lamp's beam and all under it,
# the rack's rail, the box under the square, the party's boat
# and the arches over the street with the lamps they carry
ARCHES = tuple(((x0, walk(z), z), (x1, walk(z) + 8, z)) for n, ((_, z), _) in LAMPS.items() if n >= 3 for x0, x1 in ((118, 118), (126, 126)))
HANDS_OFF = ARCHES + (((115, 83, 239), (120, 87, 241)), ((113, 84, 237), (120, 84, 238)), ((120, 85, 235), (120, 92, 245)), ((125, 84, 250), (130, 85, 250)),
             ((108, 60, 231), (136, 82, 253)), ((115, 50, 482), (121, 80, 496)))
# whole houses that keep a light: the low corner and the size of each
HOUSES = {"bakery": (94, 81, 262, 24, 14), "apothecary": (127, 81, 262, 20, 14), "cottages": (96, 79, 284, 22, 14),
          "merchant": (127, 79, 284, 28, 14), "weaver": (127, 77, 306, 24, 14), "townhall": (91, 75, 329, 26, 13),
          "tavern": (128, 75, 328, 26, 14), "smithy": (92, 73, 350, 26, 14), "chandler": (96, 71, 373, 22, 12),
          "cooper": (127, 71, 373, 24, 12), "fishmonger": (96, 69, 395, 22, 12), "tannery": (127, 69, 395, 24, 12),
          "netloft": (96, 67, 417, 22, 12), "inn": (78, 83, 229, 30, 26)}

# and heaps of the same coral, against a wall, where a hall or a shed is wider than its old lamps now reach
HEAPS = ((232, 172, 79), (250, 183, 76), (244, 172, 75), (247, 193, 73), (243, 201, 83), (254, 172, 80), (189, 183, 77),
         (244, 160, 53), (207, 172, 81), (244, 160, 66), (242, 164, 75), (164, 64, 465), (192, 192, 73), (252, 183, 85),
         (258, 193, 82), (254, 172, 73), (202, 172, 77), (197, 68, 475), (211, 172, 73), (183, 176, 80), (236, 164, 88),
         (86, 78, 328), (224, 172, 73), (236, 193, 79), (244, 160, 45), (194, 172, 77), (224, 172, 84), (250, 201, 76),
         (217, 164, 73), (225, 164, 73))


RISES = tuple(a + b for a, b in zip(MARKS["street-7"]["fire-street"][0], (1, 0, -1)))  # where whoever fell stands up beside the street's fire


def off(x, y, z):
    return any(a[0] <= x <= b[0] and a[1] <= y <= b[1] and a[2] <= z <= b[2] for a, b in HANDS_OFF)


# the broken upper floors the night's throwers stand on, with what holds each up
HELD = tuple(((x - 2, y - 9, z - 2), (x + 2, y + 1, z + 2)) for x, y, z in (
    MARKS["cooper"]["cooper-window"][0], MARKS["netloft"]["netloft-window"][0], MARKS["weaver"]["weaver-window"][0], MARKS["smithy"]["eaves"][0]))

BELFRY = (150, 105, 240)  # the one warm light in the town, high up, where the key is


def lane(x, z):
    """Where the fights go: kept clear of everything a body could catch on."""
    return abs(x - 122) <= 4 and 254 <= z < 459 or 459 <= z <= 469 or 107 <= x <= 147 and 229 <= z <= 254


class Ruin:
    def __init__(self, box, base):
        self.w, self.base = box, base  # base(x, z): the height the ground is walked at, for how far the sea has bitten
        self.keep = keeps()
        self.near = {(x + dx, z + dz) for x, y, z in self.keep for dx in (-1, 0, 1) for dz in (-1, 0, 1)}

    def shown(self, x, y, z):
        g = self.w.get
        return any(not full(g(x + a, y + b, z + c)) for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))

    def weather(self):
        """Every cell of the town that shows, turned by what it is made of."""
        w = self.w
        top = w.layers.pop()
        out = {}
        for (x, y, z), state in w.cells():
            if off(x, y, z) or (x, y, z) in self.keep and not state.startswith("potted_") or not self.shown(x, y, z):
                continue
            new = self.turn(x, y, z, state)
            if new != state:
                out[(x, y, z)] = new
        w.layers.append({**out, **top})

    def turn(self, x, y, z, state):
        n, p = split(state)
        (x0, x1, z0, z1) = TOWER
        if x0 <= x <= x1 and z0 <= z <= z1 and 84 <= y <= 105:  # the stair to the bells holds, and is lit
            return "soul_lantern" + p if n == "lantern" else state
        r, up = h(11, x, y, z), y - self.base(x, z)
        if y >= 180 and (z > 92 or x < 184 or x > 258) and n in STONE:  # the castle's walls have lost their teeth in long runs
            return AIR if smooth(39, x + z, y, 7.0) > 0.42 else state
        open_top = thin(self.w.get(x, y + 1, z))
        ground = open_top and up <= 0 and up >= -9
        wall = smooth(12, x + z, y * 1.4, 4.2) + 0.08 * (r - 0.5)
        if n in EARTH or n in ("dirt_path", "packed_mud"):
            if not open_top and (abs(x - 122) > 24 or z < 225 or y < 60):  # the banks beside the street are as wet as its ground
                return state
            return self.silt(x, y, z, r) if open_top else "rooted_dirt" if r < 0.12 else "mud" if smooth(35, x + z, y * 2, 3.0) + 0.3 * (r - 0.5) > 0.5 else "tuff"
        if n in ("sand", "sandstone"):
            return self.silt(x, y, z, r) if ground and smooth(13, x, z, 5.5) + 0.3 * (r - 0.5) > 0.3 else state
        if n in STONE:
            if ground:  # the paving, under drifts of silt, with weed in the joints beside them
                drift = smooth(13, x, z, 6.0) + 0.1 * (r - 0.5)
                if drift > 0.64:
                    return self.silt(x, y, z, r)
                if drift > 0.5:
                    return "mossy_stone_bricks" if "brick" in n else "mossy_cobblestone"
                return "cracked_stone_bricks" if n == "stone_bricks" and r < 0.3 else "cobblestone" if n == "polished_andesite" and r < 0.5 else state
            wet = wall + 0.09 * max(0, 3 - up)  # what stood longest in the weed is greenest
            if n in ("stone_bricks", "cracked_stone_bricks", "mossy_stone_bricks"):
                return "mossy_stone_bricks" if wet > 0.62 else "cracked_stone_bricks" if r < 0.25 else "stone_bricks"
            if n in ("cobblestone", "mossy_cobblestone", "andesite", "stone", "polished_andesite"):
                return "mossy_cobblestone" if wet > 0.55 else "cobblestone" if n == "polished_andesite" else n
            return "mossy_stone_bricks" if wet > 0.72 and n == "tuff_bricks" else state
        if n in PLASTER:  # plaster off to the mud behind it, in whole patches; what is left is grey to the old water's height
            return "mud_bricks" if wall > 0.6 else "packed_mud" if wall > 0.55 else "light_gray_terracotta" if up < 5 else "calcite"
        if n == "bricks":
            return "mud_bricks" if wall > 0.6 else n
        if n.endswith("_planks"):
            if up >= 3 and wall > 0.8 and not self.floor(x, y, z):
                return AIR
            return "dark_oak_planks" if n != "dark_oak_planks" and wall > 0.5 else n
        if n.endswith("oak_log") and "dark" not in n:  # bright timber has gone dark with the rest
            return ("stripped_" if "stripped" in n else "") + "dark_oak_log" + p
        if "glass" in n:
            if n.startswith(("red", "blue")):  # the rose windows
                return state if wall < 0.55 else AIR
            return pick(r, (6, AIR), (1, "cobweb"), (2, ("cyan_" if n == "glass_pane" else "gray_") + ("stained_glass_pane" if "pane" in n else "stained_glass") + p))
        if n in CLOTHS:  # the cloth of the long table, and every awning: rotted through in places, and one colour
            low = y == 84 and 114 <= x <= 131 and 239 <= z <= 241
            return CLOTHS[n] if low else AIR if smooth(17, x, z + y, 2.2) > 0.52 else CLOTHS[n]
        if n.endswith("_wall_banner"):
            return AIR if h(37, x, z) < 0.45 else ("brown" if h(38, x, z) < 0.5 else "gray") + "_wall_banner" + p
        if n.startswith("cave_vines"):
            return "pale_hanging_moss[tip=%s]" % ("false" if n.endswith("plant") else "true")
        if n in ("oak_fence", "spruce_fence"):
            return "dark_oak_fence" + p
        if n == "lantern":
            return "soul_lantern" + p
        if n in FLOWERS:
            if "half=upper" in p or (x, y, z) == RISES:
                return AIR
            return self.coral(x, y, z)
        if n == "sugar_cane":
            return AIR
        if n in GRASSES:
            return AIR if "half=upper" in p else pick(r, (3, "short_dry_grass"), (2, "tall_dry_grass"), (1, "dead_bush"), (3, AIR))
        if n.startswith("potted_"):
            return "potted_dead_bush"
        if n.endswith("_leaves"):
            if smooth(18, x + y, z - y, 2.6) > 0.42:
                return AIR
            return pick(r, (3, "pale_oak_leaves" + p), (4, "mangrove_roots[waterlogged=false]")) if "azalea" not in n else "mangrove_roots[waterlogged=false]" if r < 0.35 else AIR
        if n in ("hay_block", "melon", "pumpkin", "jack_o_lantern"):
            return pick(r, (3, "dried_kelp_block"), (2, "dead_horn_coral_block"), (1, "pale_moss_block"))
        if n.endswith(("carpet", "banner", "torch")) or n in ("water_cauldron", "cake"):
            return "cauldron" if n == "water_cauldron" else AIR
        if n.endswith("_door"):
            return state if h(19, x, z) < 0.45 else AIR
        if n == "spruce_stairs" and y == 84 and lane(x, z) and h(36, x, z) < 0.4:  # a chair or a bench gone
            return AIR
        if "candle" in n or n == "campfire":
            return state.replace("lit=true", "lit=false")
        if n == "lightning_rod":
            return "oxidized_lightning_rod" + p
        return state

    def silt(self, x, y, z, r):
        """What the sea laid down: grey, and never deep enough to hold a foot."""
        m = smooth(34, x, z, 4.5) + 0.55 * (r - 0.5)  # one drift into the next, a cell at a time
        if m < 0.36:
            return "tuff"
        if m < 0.56:
            return "gravel" if full(self.w.get(x, y - 1, z)) else "tuff"
        return ("coarse_dirt" if r < 0.3 else "tuff") if m < 0.8 else "pale_moss_block"

    def floor(self, x, y, z):
        return thin(self.w.get(x, y + 1, z)) and thin(self.w.get(x, y - 1, z))

    def coral(self, x, y, z):
        kind = CORAL[int(h(20, x // 3, z // 3) * 5)]
        return pick(h(21, x, y, z), (4, "dead_%s_coral%s" % (kind, DRY)), (4, "dead_%s_coral_fan%s" % (kind, DRY)), (3, AIR))

    def grow(self):
        """Weed, coral, lichen and silt, on what is left."""
        w = self.w
        surfaces = []
        for (x, y, z), state in list(w.cells()):
            if off(x, y, z) or not full(state) and "stairs" not in state and "slab" not in state:
                continue
            up = y - self.base(x, z)
            if -9 <= up <= 0 and split(w.get(x, y + 1, z))[0] == AIR and full(state):
                surfaces.append((x, y, z))
            if up >= 3 and split(w.get(x, y - 1, z))[0] == AIR and not state.partition("half=")[2].startswith("top") \
                    and "type=top" not in state and smooth(22, x, z, 3.0) > 0.52 and h(23, x, y, z) < 0.42:
                self.moss(x, y, z)
            if full(state) and -1 <= up <= 7 and split(state)[0] not in EARTH:
                for side, (dx, dz) in SIDES.items():
                    c = (x + dx, y, z + dz)
                    if w.holds(*c) and w.get(*c) == AIR and c not in self.keep and not off(*c):
                        r, bed = h(24, *c), smooth(25, x + z, y * 1.5, 3.0)
                        if r < 0.05 + 0.16 * (bed > 0.55):
                            w.put(*c, pick(h(26, *c), (4, "glow_lichen[%s]" % ",".join("%s=%s" % (k, "true" if k == BACK[side] else "false") for k in (
                                "down", "east", "north", "south", "up", "waterlogged", "west"))),
                                (6, "dead_%s_coral_wall_fan[facing=%s,waterlogged=false]" % (CORAL[int(h(20, x // 3, z // 3) * 5)], side))))
        self.ground(surfaces)

    def moss(self, x, y, z):
        w, long = self.w, 1 + int(3.4 * h(27, x, z))
        run = []
        for k in range(1, long + 1):
            c = (x, y - k, z)
            if w.get(*c) != AIR or w.get(x, y - k - 1, z) != AIR or c in self.keep or y - k - self.base(x, z) < 3 and lane(x, z):
                break
            run.append(c)
        for c in run:
            w.put(*c, "pale_hanging_moss[tip=%s]" % ("true" if c == run[-1] else "false"))

    def ground(self, surfaces):
        w = self.w
        pools = []
        for x, y, z in surfaces:
            c = (x, y + 1, z)
            if c in self.keep or (x, z) in self.near or w.get(*c) != AIR:
                continue
            outside = all(thin(w.get(x, y + k, z)) or "leaves" in w.get(x, y + k, z) for k in range(1, 9))
            clear = lane(x, z)
            r = h(28, x, y, z)
            # a heap lies only against a wall that runs on two cells to each side: beside a doorway there is none
            at_wall = [s for s, (dx, dz) in SIDES.items() if all(
                full(w.get(x + dx + k * dz, y + h_, z + dz + k * dx)) for h_ in (1, 2) for k in (-2, -1, 0, 1, 2))]
            if outside and not clear and smooth(29, x, z, 4.5) > 0.76 and all(
                    full(w.get(x + dx, y, z + dz)) or w.get(x + dx, y, z + dz).startswith("water") for dx, dz in SIDES.values()) and full(w.get(x, y - 1, z)):
                pools.append((x, y, z))
                continue
            if at_wall and not clear and smooth(30, x, z, 4.0) > 0.56:
                w.put(*c, pick(r, (4, "mud"), (2, "packed_mud"), (1, "dead_brain_coral_block"), (2, "pale_moss_block")))
                if r > 0.5 and w.get(x, y + 2, z) == AIR:
                    w.put(x, y + 2, z, self.coral(x, y + 2, z))
                continue
            if clear and abs(x - 122) <= 3 or w.get(x, y, z).startswith(("dirt_path", "farmland")):
                continue
            if r < (0.05 if outside else 0.10):
                w.put(*c, self.coral(x, y + 1, z))
            elif r < 0.11 and split(w.get(x, y, z))[0] in EARTH:
                w.put(*c, "tall_dry_grass" if r < 0.08 else "short_dry_grass")
        for x, y, z in pools:  # a pool a block deep, and here and there something in it that shines
            w.put(x, y, z, "water[level=0]")
        for x, y, z in pools:
            if h(31, x, z) < 0.22 and full(w.get(x, y - 1, z)):
                w.put(x, y, z, "sea_pickle[pickles=%d,waterlogged=true]" % (2 + int(3 * h(32, x, z))))

    def lights(self):
        """A heap of coral with a light in it on the floor of every house: what shows at the windows."""
        w = self.w
        for i, (name, (x0, y0, z0, dx, dz)) in enumerate(sorted(HOUSES.items())):
            y, best = y0 + 1, None
            for x in range(x0 + 2, x0 + dx - 2):
                for z in range(z0 + 2, z0 + dz - 2):
                    if (x, z) in self.near or not all(w.get(x, y + k, z) == AIR for k in (0, 1)) or not full(w.get(x, y - 1, z)):
                        continue
                    if all(thin(w.get(x, y + k, z)) for k in range(2, 9)):
                        continue
                    room = sum(w.get(x + a, y, z + b) == AIR for a in (-2, -1, 0, 1, 2) for b in (-2, -1, 0, 1, 2))
                    score = -room + 3 * h(33, x, z)
                    if best is None or score < best[0]:
                        best = (score, x, z)
            if best:
                self.heap(i, best[1], y, best[2])
        for i, z in enumerate(range(268, 456, 11)):  # and at the street's edge, now one side, now the other, with dark between
            side = 1 if i % 2 else -1
            spots = [(x, y, z + k) for k in (0, 1, -1, 2, -2, 3) for x in (122 + 5 * side, 122 + 6 * side, 122 + 7 * side) for y in range(town_base(x, z + k) + 2, town_base(x, z + k) - 1, -1)]
            for x, y, zz in spots:
                if (x, zz) not in self.near and w.get(x, y, zz) == AIR == w.get(x, y + 1, zz) and full(w.get(x, y - 1, zz)):
                    self.heap(i, x, y, zz)
                    break

    def heap(self, i, x, y, z):
        w = self.w
        w.put(x, y, z, "sea_lantern" if i % 3 else "verdant_froglight[axis=y]")
        w.put(x, y + 1, z, "dead_%s_coral_fan%s" % (CORAL[i % 5], DRY))
        for k, (a, b) in enumerate(SIDES.values()):  # coral grown up round it on two sides or three
            c = (x + a, y, z + b)
            if w.holds(*c) and w.get(*c) == AIR and full(w.get(x + a, y - 1, z + b)) and c not in self.keep:
                shut = (i + k) % 4 < 2 and (x + a, z + b) not in self.near and not lane(x + a, z + b) and all(
                    thin(w.get(x + 2 * a + j * b, y, z + 2 * b + j * a)) for j in (-1, 0, 1))
                w.put(*c, "dead_%s_coral_%s" % (CORAL[i % 5], "block" if shut else "fan" + DRY))

    def settle(self):
        """Whatever has lost what it hung on or stood on is gone too."""
        w = self.w
        todo = {(x + a, y + b, z + c) for x, y, z in w.layers[-1] for a, b, c in (
            (0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))}
        while todo:
            again = set()
            for c in todo:
                if not w.holds(*c) or c in self.keep or off(*c):
                    continue
                s = w.get(*c)
                if s != AIR and not self.held(c, s):
                    w.put(*c, AIR)
                    x, y, z = c
                    again |= {(x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, z + 1), (x, y, z - 1)}
            todo = again

    def held(self, c, s):
        (x, y, z), (n, p), g = c, split(s), self.w.get
        below, above = g(x, y - 1, z), g(x, y + 1, z)
        bn = split(below)[0]
        if "hanging=true" in p or n == "pale_hanging_moss" or "hanging_sign" in n and "wall" not in n or n == "hanging_roots":
            return n == split(above)[0] or not thin(above) or split(above)[0] == "iron_chain"
        if n == "iron_chain" and "axis=y" in p:
            return not thin(above) or above == s
        if "facing=" in p and ("wall_" in n or n == "ladder"):
            f = p.partition("facing=")[2].partition(",")[0].rstrip("]")
            dx, dz = SIDES[BACK[f]]
            q = g(x + dx, y, z + dz)
            return full(q) or n.endswith("sign") and not thin(q)
        if n == "glow_lichen":
            return any("%s=true" % k in p and full(g(x + dx, y, z + dz)) for k, (dx, dz) in SIDES.items())
        if n in ("short_dry_grass", "tall_dry_grass", "dead_bush") or n in GRASSES or n in FLOWERS:
            return bn in EARTH or "half=upper" in p
        if n.endswith(("_coral", "_coral_fan")) or n == "sea_pickle":
            return full(below)
        if n.endswith("_door"):
            return "_door" in below if "half=upper" in p else full(below) and "_door" in above
        if thin(s) and n not in ("water", "cobweb", "light", "vine", "tripwire", "iron_chain", "sugar_cane", "lily_pad", "scaffolding", "lever") \
                and "rod" not in n and "button" not in n:
            return not thin(below)
        return True


def night(town, castle):
    """Everything the turn changes, as one layer over each box."""
    town.layer()
    castle.layer()
    down = Collapse(town, keeps(), thin, full, lane, HELD + HANDS_OFF, HELD)
    down.bring_down(FALLEN, 1000)
    down.bring_down(FESTIVAL, 2000)
    great = HELD + HANDS_OFF + (((TOWER[0], 84, TOWER[2]), (TOWER[1], 107, TOWER[3])),)
    Collapse(town, keeps(), thin, full, lambda x, z: lane(x, z) or 224 <= z <= 234, great).bring_down(CATHEDRAL, 3000)
    Collapse(castle, keeps(), thin, full, lambda x, z: False).bring_down(CASTLE, 4000)
    town.layer()
    castle.layer()
    seabed(town)
    for box, base in ((town, town_base), (castle, lambda x, z: 164)):
        r = Ruin(box, base)
        r.weather()
        r.grow()
        if box is town:
            r.lights()
            box.put(*BELFRY, "ochre_froglight[axis=y]")
        for i, cell in enumerate(HEAPS):
            if box.holds(*cell) and full(box.get(cell[0], cell[1] - 1, cell[2])) and thin(box.get(*cell)):
                r.heap(i, *cell)
        if box is town:  # the weather took what some of the awnings still held by
            for name, (row, y0, _) in sorted(FESTIVAL.items()):
                if name.startswith("stall-"):
                    down.loosen(row, y0, y0 + 8, {})
        r.settle()
        box.flatten()
        pits.fill(box, r.keep)


# --- the harbour's floor, laid while the water still stands over it, to be seen when the tide is out ------------------
WRECK = (106, 56, 485, 501)  # her keel's column and height, and the rows she lies along


SMACKS = ((129, 476, 8),)  # a small boat on the harbour's floor, the way she settled


def smack(t, i, x, z, long):
    """A fishing boat lying over on one side: that side's planks in the silt, the other's half gone, the mast across her."""
    y, lean = sorted(floor(t, x, z + k) for k in range(long))[long // 2] + 1, 1 if i % 2 else -1
    for k in range(long):
        wide = 2 if 0 < k < long - 1 else 1
        for a in range(-wide, wide + 1):  # silt under her wherever the floor falls away
            for b in range(floor(t, x + a, z + k) + 1, y):
                t.put(x + a, b, z + k, "packed_mud" if h(51, a, b, k) < 0.5 else "tuff")
        t.put(x, y, z + k, "dark_oak_planks" if h(48, i, k) < 0.85 else "packed_mud")
        for j in range(1, wide + 1):
            for side, gone in ((lean, 0.1), (-lean, 0.45)):
                if h(49, i, k, j * side) >= gone:
                    t.put(x + side * j, y + j - (side == lean), z + k, "spruce_planks" if h(50, i, k, j) < 0.5 else "stripped_spruce_wood[axis=z]")
    for j in range(5):
        if t.get(x + lean * (j - 1), y + 2, z + 2).startswith(("water", AIR)):
            t.put(x + lean * (j - 1), y + 2, z + 2, "stripped_spruce_log[axis=x]")


def seabed(t):
    """Silt, coral in heaps with a light in some, and the ribs of a ship that never left."""
    for x in range(92, 142):
        for z in range(476, 505):
            y = floor(t, x, z)
            if y > 60 or split(t.get(x, y, z))[0] not in ("sand", "sandstone", "gravel", "stone", "dirt", "clay"):
                continue
            n, r = smooth(41, x, z, 5.0), h(42, x, z)
            n += 0.4 * (r - 0.5)
            t.put(x, y, z, "dead_brain_coral_block" if n < 0.22 else "gravel" if n < 0.45 else "tuff" if n < 0.7 else "packed_mud")
            if any(abs(x - a) < 3 and abs(z - b) < 3 for a, b in ((123, 487), (128, 493), (122, 480))) or 115 <= x <= 121 and z > 481:
                continue
            q = h(43, x, z)
            if q < 0.045:
                kind = CORAL[int(h(44, x // 4, z // 4) * 5)]
                t.put(x, y + 1, z, pick(h(45, x, z), (2, "dead_%s_coral%s" % (kind, DRY)), (2, "dead_%s_coral_fan%s" % (kind, DRY))))
    for i, (x, z) in enumerate(((108, 481), (131, 484), (111, 498), (134, 496), (124, 500), (98, 494))):
        y = floor(t, x, z)
        for a in range(-2, 3):
            for b in range(-2, 3):
                hi = 2.4 - 1.05 * (a * a + b * b) ** 0.5 + 1.2 * h(46, x + a, z + b)
                for k in range(1, int(hi) + 1):
                    if floor(t, x + a, z + b) >= y - 1:
                        t.put(x + a, y + k, z + b, "dead_%s_coral_block" % CORAL[(i + k) % 5])
        t.put(x, y + 2, z, "verdant_froglight[axis=y]")
    t.put(112, 55, 489, "dead_brain_coral_block")  # and one in the dark under the jetty
    t.put(112, 56, 489, "sea_lantern")
    for i, (x, z, long) in enumerate(SMACKS):
        smack(t, i, x, z, long)
    x0, y0, z0, z1 = WRECK
    # ribs all of one shape, a pair every second row, narrowing to the stem; the keel under them; two strakes left a side
    curve = ((1, 0), (2, 0), (3, 1), (4, 2), (4, 3), (4, 4), (3, 5))
    wood = "stripped_dark_oak_wood[axis=%s]"
    for z in range(z0, z1 + 1):
        t.put(x0, y0, z, wood % "z")
        short = max(0, z - (z1 - 5)) // 2  # how much narrower she is here
        for side in (-1, 1):
            shape = [(max(dx - short, 0), dy) for dx, dy in curve]
            if (z - z0) % 2 == 0:
                gone = 0 if h(47, z, side) < 0.6 else 2
                for dx, dy in shape[:len(shape) - gone]:
                    t.put(x0 + side * dx, y0 + dy, z, wood % "y")
            elif z < z1 - 3 - 5 * (side > 0):
                for dx, dy in (shape[2], shape[3]):
                    t.put(x0 + side * dx, y0 + dy, z, "dark_oak_planks")
    for k in range(7):  # the stem
        t.put(x0, y0 + k, z1 + 1 + (k + 1) // 3, wood % "y")
    for k in range(5):  # and the sternpost
        t.put(x0, y0 + k, z0 - 1, wood % "y")


def town_base(x, z):
    """The walk plane of the terrace a house stands on: the street's own, held level the length of each terrace."""
    return 84 if z < 254 else 64 if z >= 456 else walk(z)
