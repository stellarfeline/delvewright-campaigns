"""The town drowned for three hundred years and stood up out of the sea again: every cell the night changes.

The houses keep their walls, their roofs and their timber, so that each is the one the party passed that afternoon. What
the sea did is laid over them by rule: plaster off to the mud behind it, roofs open, cloth gone to the colour of clay,
silt on the paving and against the walls, weed under every eave, dead coral where the flowers were. The light is part of
it: weak cold lights, in the old lanterns, in the pools and inside the houses, so that no street is black."""
import json, os
from cells import AIR, h, smooth, split, pick
from dress import TOWER, floor
from dsl import PREFABS
from marks import MARKS, MEANWHILE, walk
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
FADED = {"red_wool": "red_terracotta", "yellow_wool": "yellow_terracotta", "light_blue_wool": "light_blue_terracotta",
         "blue_wool": "blue_terracotta", "white_wool": "white_terracotta", "green_wool": "green_terracotta",
         "lime_wool": "lime_terracotta", "light_gray_wool": "light_gray_terracotta", "brown_wool": "brown_terracotta",
         "cyan_wool": "cyan_terracotta", "orange_wool": "orange_terracotta"}
GROUND = {"grass_block", "dirt_path", "coarse_dirt", "packed_mud", "rooted_dirt", "podzol", "gravel", "moss_block", "dirt"}
EARTH = {"grass_block", "dirt", "coarse_dirt", "rooted_dirt", "podzol", "moss_block", "pale_moss_block"}
CORAL = ("tube", "brain", "bubble", "fire", "horn")
DRY = "[waterlogged=false]"
PART = ("stairs", "slab", "fence", "wall", "pane", "leaves", "gate", "bars", "trapdoor", "_door", "bed", "cauldron", "anvil",
        "grindstone", "hopper", "composter", "chest", "lectern", "campfire", "bell", "path", "farmland", "roots")
THIN = {AIR, "water", "cobweb", "light", "vine", "glow_lichen", "ladder", "tripwire", "lever", "iron_chain", "lily_pad", "flower_pot",
        "cake", "scaffolding", "lightning_rod", "decorated_pot", "sugar_cane", "sea_pickle", "pale_hanging_moss",
        "pale_moss_carpet", "dead_bush", "short_dry_grass", "tall_dry_grass", "hanging_roots", "kelp", "kelp_plant", "seagrass"}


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
# the day's own work that is not the sea's to touch: the long table, the box under the square, the party's boat
HANDS_OFF = (((109, 84, 231), (135, 100, 252)), ((116, 83, 240), (119, 83, 240)), ((108, 60, 231), (136, 82, 253)), ((115, 50, 482), (121, 80, 496)))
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


def off(x, y, z):
    return any(a[0] <= x <= b[0] and a[1] <= y <= b[1] and a[2] <= z <= b[2] for a, b in HANDS_OFF)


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
            if off(x, y, z) or (x, y, z) in self.keep or not self.shown(x, y, z):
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
        open_top = thin(self.w.get(x, y + 1, z))
        ground = open_top and up <= 0 and up >= -9
        wall = smooth(12, x + z, y * 1.4, 3.6)
        silt = smooth(13, x, z, 5.5)
        low = up <= 3
        if n == "grass_block":
            if silt > 0.62:
                return self.silt(x, y, z, r)
            if silt < 0.3:
                return pick(r, (7, "pale_moss_block"), (2, "moss_block"), (1, state))
            return pick(r, (5, "pale_moss_block" if smooth(36, x, z, 3.0) > 0.45 else "coarse_dirt"), (2, state), (1, "rooted_dirt"))
        if n in ("dirt_path", "coarse_dirt"):
            return self.silt(x, y, z, r)
        if n in ("sand", "sandstone"):
            return self.silt(x, y, z, r) if ground and silt > 0.4 else state
        if n in STONE:
            if ground and silt > 0.66:
                return self.silt(x, y, z, r)
            bite = wall if not ground else smooth(14, x, z, 3.5)
            if ground:  # weed in patches, sea-green stone in the heart of the largest
                bite += 0.1 * (r - 0.5)
                if bite > 0.86:
                    return "prismarine_bricks" if smooth(35, x, z, 2.5) > 0.45 else "prismarine"
                if bite > 0.6:
                    return "mossy_stone_bricks" if "brick" in n else "mossy_cobblestone"
                return state if r < 0.8 else "tuff" if n in ("cobblestone", "andesite", "stone") else "cracked_stone_bricks" if "stone_bricks" in n else state
            if low and bite > 0.72:
                return pick(r, (3, "prismarine_bricks"), (3, "prismarine"), (2, "dark_prismarine"), (4, "mossy_stone_bricks"))
            if n in ("cobblestone", "mossy_cobblestone", "andesite", "stone", "tuff"):
                return pick(r, (4, n), (4, "mossy_cobblestone"), (1, "tuff"), (1, "cobbled_deepslate"))
            if n in ("stone_bricks", "cracked_stone_bricks", "mossy_stone_bricks"):
                return pick(r, (4, "stone_bricks"), (4 if low else 2, "mossy_stone_bricks"), (3, "cracked_stone_bricks"))
            if n == "tuff_bricks":
                return pick(r, (6, n), (2 if low else 1, "mossy_stone_bricks"), (1, "cracked_stone_bricks"), (1, "tuff"))
            return state
        if n in PLASTER:
            if wall > 0.64:
                return pick(r, (6, "mud_bricks"), (3, "packed_mud"))
            return pick(r, (5, "calcite"), (3, "dead_brain_coral_block"), (2, "diorite"), (2, "light_gray_terracotta"))
        if n == "bricks":
            return pick(r, (5, n), (3, "mud_bricks"), (1, "granite"))
        if n.endswith("_planks"):
            if up >= 3 and wall > 0.8 and not self.floor(x, y, z):
                return AIR
            return pick(r, (6, n), (2, "dark_oak_planks"), (2, "warped_planks"))
        if n in ("spruce_log", "oak_log", "dark_oak_log") and wall > 0.7:
            return "warped_stem" + p
        if up > 3 and n.startswith(("deepslate_tile", "spruce_stairs", "spruce_slab", "dark_oak_stairs", "dark_oak_slab", "oak_stairs", "oak_slab")):
            if smooth(15, x + 0.6 * y, z, 3.4) > 0.75:  # the roof is open here
                return AIR
            if smooth(16, x, z + 0.6 * y, 3.0) > 0.68:
                if n.startswith("deepslate_tile"):
                    return "dark_prismarine" + n[len("deepslate_tile"):].removeprefix("s") + p if n != "deepslate_tiles" else "dark_prismarine"
                return "warped_" + n.rpartition("_")[2] + p
            return state
        if "glass" in n:
            if n.startswith(("red", "blue", "yellow")):  # the rose windows
                return state if wall < 0.55 else AIR
            return pick(r, (6, AIR), (1, "cobweb"), (2, ("cyan_" if n == "glass_pane" else "gray_") + ("stained_glass_pane" if "pane" in n else "stained_glass") + p))
        if n in FADED:
            return AIR if smooth(17, x, z + y, 2.2) > 0.6 else FADED[n]
        if n == "lantern":
            return "soul_lantern" + p
        if n in FLOWERS:
            if "half=upper" in p:
                return AIR
            return self.coral(x, y, z)
        if n in GRASSES:
            return AIR if "half=upper" in p else pick(r, (3, "short_dry_grass"), (2, "tall_dry_grass"), (1, "dead_bush"), (3, AIR))
        if n.startswith("potted_"):
            return "potted_dead_bush"
        if n.endswith("_leaves"):
            if smooth(18, x + y, z - y, 2.6) > 0.42:
                return AIR
            return pick(r, (5, state), (2, "mangrove_roots[waterlogged=false]"))
        if n in ("hay_block", "melon", "pumpkin", "jack_o_lantern"):
            return pick(r, (3, "dried_kelp_block"), (2, "dead_horn_coral_block"), (1, "moss_block"))
        if n.endswith(("carpet", "banner", "torch")) or n in ("water_cauldron", "cake") or n.endswith("_bed"):
            return "cauldron" if n == "water_cauldron" else AIR
        if n.endswith("_door"):
            return state if h(19, x, z) < 0.45 else AIR
        if "candle" in n or n == "campfire":
            return state.replace("lit=true", "lit=false")
        if n == "lightning_rod":
            return "oxidized_lightning_rod" + p
        return state

    def silt(self, x, y, z, r):
        """What the sea laid down: grey, and never deep enough to hold a foot."""
        loose = full(self.w.get(x, y - 1, z))
        m = smooth(34, x, z, 3.2) + 0.16 * (r - 0.5)  # in drifts, not cell by cell
        return "clay" if m < 0.46 else "gravel" if m < 0.78 and loose else "tuff" if m < 0.78 else "packed_mud"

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
                w.put(*c, pick(r, (4, "clay"), (2, "packed_mud"), (2, "dead_brain_coral_block"), (2, "pale_moss_block")))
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

    def heap(self, i, x, y, z):
        w = self.w
        w.put(x, y, z, "dead_brain_coral_block")
        w.put(x, y + 1, z, ("verdant_froglight[axis=y]", "sea_lantern", "verdant_froglight[axis=y]")[i % 3])
        for a, b in SIDES.values():
            if w.get(x + a, y, z + b) == AIR and full(w.get(x + a, y - 1, z + b)):
                w.put(x + a, y, z + b, "dead_%s_coral_fan%s" % (CORAL[i % 5], DRY))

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
    seabed(town)
    for box, base in ((town, town_base), (castle, lambda x, z: 164)):
        r = Ruin(box, base)
        r.weather()
        r.grow()
        if box is town:
            r.lights()
            box.put(*BELFRY, "ochre_froglight[axis=y]")
        for i, cell in enumerate(HEAPS):
            if box.holds(*cell):
                r.heap(i, *cell)
        r.settle()


# --- the harbour's floor, laid while the water still stands over it, to be seen when the tide is out ------------------
WRECK = (106, 56, 485, 501)  # her keel's column and height, and the rows she lies along


def seabed(t):
    """Silt, coral in heaps with a light in some, and the ribs of a ship that never left."""
    for x in range(92, 142):
        for z in range(476, 505):
            y = floor(t, x, z)
            if y > 60 or split(t.get(x, y, z))[0] not in ("sand", "sandstone", "gravel", "stone", "dirt", "clay"):
                continue
            n, r = smooth(41, x, z, 5.0), h(42, x, z)
            n += 0.14 * (r - 0.5)
            t.put(x, y, z, "dead_brain_coral_block" if n < 0.22 else "gravel" if n < 0.5 else "clay" if n < 0.76 else "packed_mud")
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
