"""What the day has standing that the festival's town did not: the street lamps' posts, the casks' beds, the slip and the
jetty, the party's boat and its chain, the bar at the harbour's mouth, the board and the chairs on the quay, and the
sail over the castle; and the square's own festival round the long table, which is `table.py`'s with its lamp."""
import table
from cells import AIR, h, pick, smooth, split
from marks import CASKS, LAMPS, MARKS, POSTS, POST_HEIGHT, walk

POST = "stripped_dark_oak_log[axis=y]"
BEAM_X, BEAM_Z = "stripped_dark_oak_log[axis=x]", "stripped_dark_oak_log[axis=z]"
DRY = ",waterlogged=false]"
COLOURS = ("red", "yellow", "light_blue", "white")


def stair(kind, facing, wet=False):
    return "%s[facing=%s,half=bottom,shape=straight,waterlogged=%s]" % (kind, facing, "true" if wet else "false")


def fence(kind, wet=False, **to):
    return kind + "[" + ",".join("%s=%s" % (k, "true" if to.get(k) else "false") for k in (
        "east", "north", "south", "waterlogged", "west")).replace("waterlogged=false", "waterlogged=" + ("true" if wet else "false")) + "]"


def chain(axis, wet=False):
    return "iron_chain[axis=%s,waterlogged=%s]" % (axis, "true" if wet else "false")


def lantern(hung, kind="lantern", wet=False):
    return "%s[hanging=%s,waterlogged=%s]" % (kind, "true" if hung else "false", "true" if wet else "false")


def banner(colour, facing):
    return "%s_wall_banner[facing=%s]" % (colour, facing)


def hang(t, x, y, z, facing, i):
    """A banner on a wall, where there is a wall and room for it."""
    dx, dz = {"north": (0, 1), "south": (0, -1), "east": (-1, 0), "west": (1, 0)}[facing]
    if t.holds(x, y, z) and t.get(x, y, z) == AIR and t.get(x, y - 1, z) == AIR and "brick" in t.get(x + dx, y, z + dz) + "brick" * t.get(x + dx, y, z + dz).startswith(("polished", "tuff", "cobble", "andesite")):
        t.put(x, y, z, banner(COLOURS[i % 4], facing))


def nave(t):
    """The church dressed for the day: a banner on every pillar, and flowers at the ends of the benches."""
    for i, x in enumerate(range(158, 195)):
        hang(t, x, 89, 226, "south", i // 4)
        hang(t, x, 89, 232, "north", i // 4 + 1)


def garland(t, cells, tag, most=0.72):
    """Green and blossom tied along timber: most of `cells`, where nothing stands."""
    for c in cells:
        if t.get(*c) == AIR and h(81, tag, *c) < most:
            t.put(*c, pick(h(82, tag, *c), (3, "flowering_azalea_leaves"), (2, "azalea_leaves")) + "[distance=1,persistent=true,waterlogged=false]")


def streets(t):
    """The lamps' posts and beams, hung with pennants; no lamp yet. The casks' beds, and their way swept."""
    for n, ((x, z), (wx, wz)) in LAMPS.items():
        y = walk(z)
        if n >= 3:
            for px in (118, 126):
                t.fill(px, y, z, px, y + 7, z, POST)
            t.fill(118, y + 8, z, 126, y + 8, z, BEAM_X)
            for i, px in enumerate((119, 121, 123, 125)):  # banners on both faces of the beam, and green along its back
                for side, facing in ((-1, "north"), (1, "south")):
                    t.put(px, y + 8, z + side, banner(COLOURS[(i + n) % 4], facing))
            garland(t, [(px, y + 9, z) for px in range(118, 127)] + [(px, y + 6, z + dz) for px in (118, 126) for dz in (-1, 1)], n)
            wy = walk(wz)
            t.fill(118, wy, wz, 118, wy + 1, wz, fence("dark_oak_fence"))
            t.fill(wx, wy, wz, wx, wy + 1, wz, AIR)
        elif n == 1:
            t.fill(x, y, 462, x, y + 7, 462, POST)
            t.fill(x, y + 8, 462, x, y + 8, z, BEAM_Z)
            t.put(x, y + 7, 463, fence("dark_oak_fence", north=1))
            for cz in (463, 465):
                t.put(x + 1, y + 8, cz, banner(COLOURS[cz % 4], "east"))
                t.put(x - 1, y + 8, cz, banner(COLOURS[cz % 4 + 1 & 3], "west"))
            garland(t, [(x, y + 9, cz) for cz in range(462, z + 1)], n)
        else:
            t.fill(115, y, z, 115, y + 7, z, POST)
            t.fill(115, y + 8, z, x, y + 8, z, BEAM_X)
            t.put(116, y + 7, z, fence("dark_oak_fence", west=1))
            for px in (117, 119):
                t.put(px, y + 8, z - 1, banner(COLOURS[px % 4], "north"))
                t.put(px, y + 8, z + 1, banner(COLOURS[px % 4], "south"))
            garland(t, [(px, y + 9, z) for px in range(115, x + 1)], n)
    for x, z in CASKS.values():
        y = walk(z)
        t.fill(x - 1, y, z - 1, x + 1, y + 3, z + 2, AIR)
    t.fill(118, walk(338), 338, 119, walk(338) + 3, 339, AIR)
    t.fill(125, walk(338), 338, 127, walk(338) + 3, 339, AIR)
    for pair in POSTS.values():
        for x, z in pair:
            t.fill(x, walk(z), z, x, walk(z) + POST_HEIGHT - 1, z, "stripped_spruce_log[axis=y]")
    for lo, hi in ((268, 308), (335, 375)):
        for z in range(lo, hi + 1):
            t.fill(120, walk(z), z, 124, walk(z) + 2, z, AIR)


def quay(t):
    for x in (105, 106, 107, 108):
        t.put(x, 64, 460, stair("spruce_stairs", "north"))
    for x in (112, 114):
        t.fill(x, 64, 459, x, 66, 459, POST)
    t.put(113, 64, 459, "spruce_planks")
    t.fill(113, 65, 459, 113, 66, 459, "spruce_planks")
    t.fill(112, 67, 459, 114, 67, 459, "spruce_slab[type=bottom" + DRY)
    for x in (99, 142):  # poles for the bunting
        t.fill(x, 64, 458, x, 70, 458, "stripped_spruce_log[axis=y]")
        t.put(x, 71, 458, lantern(False))
    for x, z in ((109, 470), (SLIP[1] + 1, 469)):  # and two at the water; the second a row back, or it shuts the ledge the dead and the Guest come up by
        t.fill(x, 64, z, x, 68, z, "stripped_spruce_log[axis=y]")
        t.put(x, 69, z, lantern(False))
    stall(t, *STALLS["fish"], y=64)
    for x, z, s in ((110, 459, "potted_red_tulip"), (116, 459, "barrel[facing=up,open=false]"), (129, 459, "barrel[facing=up,open=false]"),
                    (130, 459, "hay_block[axis=x]"), (131, 459, "potted_oxeye_daisy"), (143, 459, "barrel[facing=up,open=false]"),
                    (111, 459, "potted_azure_bluet"), (134, 459, "potted_pink_tulip")):
        if t.get(x, 64, z) == AIR:
            t.put(x, 64, z, s)


# --- the square --------------------------------------------------------------------------------------------------------
STAGE = (133, 136, 229, 234)
FLOOR = (124, 131, 229, 235)  # the dancers' boards, flush with the paving
POLES = ((136, 229), (136, 250))
STALLS = {  # low corner, high corner of each roof, the way it sells, its two colours, what is on its boards
    "flowers": ((115, 229), (119, 231), "south", ("lime_wool", "white_wool"),
                ("potted_red_tulip", "potted_azure_bluet", "flowering_azalea_leaves[distance=1,persistent=true,waterlogged=false]", "potted_pink_tulip", "potted_cornflower")),
    "pies": ((109, 229), (113, 231), "south", ("red_wool", "white_wool"),
             ("cake[bites=0]", "white_candle[candles=3,lit=true,waterlogged=false]", "melon", "cake[bites=3]", "pumpkin")),
    "fish": ((136, 459), (140, 461), "south", ("blue_wool", "white_wool"),
             ("dried_kelp_block", "barrel[facing=up,open=false]", "potted_cornflower", "lantern[hanging=false,waterlogged=false]", "sea_pickle[pickles=1,waterlogged=false]")),
    "lanterns": ((132, 252), (136, 254), "north", ("light_blue_wool", "yellow_wool"),
                 ("lantern[hanging=false,waterlogged=false]", "decorated_pot[cracked=false,facing=north,waterlogged=false]",
                  "lantern[hanging=false,waterlogged=false]", "potted_oxeye_daisy", "lantern[hanging=false,waterlogged=false]"))}
BOARDS = ((114, 249), (133, 247))  # small tables, three long, a bench on both sides


def pergola(t):
    """Over the long table: four posts, beams and slats grown over with blossom, and the lamp's own beam among them."""
    y, xs, (z0, z1) = table.WALK, (117, 123), table.POSTS
    top = table.BEAM
    for x in xs:
        for z in (z0, z1):
            t.fill(x, y, z, x, top - 1, z, POST)
    for z in (z0, z1):
        t.fill(115, top, z, 125, top, z, BEAM_X)
    for x in xs:
        t.fill(x, top, z0 + 1, x, top, z1 - 1, BEAM_Z)
    slats = range(z0 + 1, z1, 2)
    for z in slats:
        t.fill(115, top + 1, z, 125, top + 1, z, "spruce_slab[type=bottom" + DRY)
    garland(t, [(x, top + 1, z) for x in range(115, 126) for z in range(z0, z1 + 1)], 9, 0.62)
    garland(t, [(x + dx, top - 1, z) for x in xs for z in (z0, z1) for dx in (-1, 1)]
            + [(x, top - 1, z + dz) for x in xs for z, dz in ((z0, 1), (z1, -1))], 10, 0.9)
    garland(t, [(x + dx, y, z + dz) for x in xs for z, dz in ((z0, -1), (z1, 1)) for dx in (-1, 1)], 11, 1.0)
    for x in xs:
        for z in (z0 + 3, z1 - 3):
            t.put(x, top - 1, z, lantern(True))
    for x in (115, 125):
        for z in (z0, z1):
            for k in range(1, 2 + int(3 * h(83, x, z))):
                t.put(x, top - k, z, "cave_vines_plant[berries=true]")
            t.put(x, top - k, z, "cave_vines[age=25,berries=true]")


def stall(t, lo, hi, sells, wools, goods, y=table.WALK):
    """Its counter stands off a place's edge and the cask at its back is bare: where wares fill the room under the roof on an
    edge, the first floor over them is the roof."""
    (x0, z0), (x1, z1) = lo, hi
    front, back = (z0, z1) if sells == "north" else (z1, z0)
    for x in (x0, x1):
        for z in (z0, z1):
            t.fill(x, y, z, x, y + 2, z, fence("spruce_fence"))
    for x in range(x0, x1 + 1):
        t.put(x, y, front, "spruce_planks" if x in (x0, x1) else "barrel[facing=%s,open=false]" % sells)
        if x in (x0, x1):
            t.fill(x, y + 1, front, x, y + 2, front, fence("spruce_fence"))
        for z in range(z0, z1 + 1):
            t.put(x, y + 3 + (z not in (z0, z1)), z, wools[(x - x0) % 2])
    for i, x in enumerate(range(x0 + 1, x1)):
        t.put(x, y + 1, front, goods[i])
    t.put(x0 + 1, y, back, "barrel[facing=up,open=false]")
    t.put((x0 + x1) // 2, y + 3, (z0 + z1) // 2, lantern(True))


def square(t):
    """A festival round the long table: boards to dance on and a stage by them, stalls, small tables, flowers, casks."""
    y = table.WALK
    for x, z in ((128, 230), (131, 230), (134, 230)):  # the festival's pots, where the dancers are now
        t.put(x, y, z, AIR)
    pergola(t)
    x0, x1, z0, z1 = FLOOR
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            edge = x in (x0, x1), z in (z0, z1)
            t.put(x, y - 1, z, "stripped_spruce_log[axis=%s]" % ("z" if edge[0] else "x") if any(edge)
                  else "oak_planks" if (x // 2 + z // 2) % 2 else "spruce_planks")
    x0, x1, z0, z1 = STAGE
    t.fill(x0, y, z0, x1, y, z1, "spruce_planks")
    for z in range(z0, z1 + 1):
        t.put(x0, y, z, "stripped_spruce_log[axis=z]")
    for z, s in ((230, "note_block[instrument=harp,note=8,powered=false]"), (233, "jukebox[has_record=false]")):
        t.put(134, y + 1, z, s)
    for z in (231, 232):
        t.put(135, y + 1, z, stair("spruce_stairs", "east"))
    t.put(133, y + 1, 229, "potted_allium")
    t.put(133, y + 1, 234, "potted_red_tulip")
    for x, z in POLES + ((136, 234),):
        base = y + (STAGE[0] <= x <= STAGE[1] and STAGE[2] <= z <= STAGE[3])
        t.fill(x, base, z, x, y + 7, z, "stripped_spruce_log[axis=y]")
        t.put(x, y + 8, z, lantern(False))
    t.fill(136, y + 6, 230, 136, y + 6, 233, "stripped_spruce_log[axis=z]")
    for i, z in enumerate(range(230, 234)):
        t.put(135, y + 6, z, banner(COLOURS[i], "west"))
    garland(t, [(136, y + 7, z) for z in range(230, 234)], 12, 1.0)
    for name, row in STALLS.items():
        if name != "fish":  # hers is on the quay
            stall(t, *row)
    for x, z in BOARDS:
        for i in range(3):
            t.put(x + i, y, z, "oak_slab[type=top" + DRY)
            t.put(x + i, y, z - 1, stair("spruce_stairs", "north"))
            t.put(x + i, y, z + 1, stair("spruce_stairs", "south"))
        for i, s in enumerate(("white_candle[candles=2,lit=true,waterlogged=false]", "potted_oxeye_daisy", "cake[bites=1]")):
            t.put(x + i, y + 1, z, s)
    # casks and the harvest, against the edges
    for x, dy, z, s in ((108, 0, 233, "barrel[facing=up,open=false]"), (108, 0, 234, "barrel[facing=east,open=false]"), (108, 1, 233, "pumpkin"),
                        (108, 0, 235, "hay_block[axis=x]"), (108, 0, 236, "hay_block[axis=x]"), (108, 1, 235, "jack_o_lantern[facing=east]"),
                        (109, 0, 235, "melon"), (108, 0, 251, "barrel[facing=up,open=false]"), (108, 0, 252, "hay_block[axis=z]"),
                        (137, 0, 251, "barrel[facing=up,open=false]"), (137, 0, 252, "barrel[facing=up,open=false]"), (137, 1, 251, "pumpkin"),
                        (137, 0, 229, "hay_block[axis=z]"), (137, 0, 230, "pumpkin"), (121, 0, 229, "jack_o_lantern[facing=south]"),
                        (109, 0, 252, "potted_allium"), (111, 0, 252, "potted_red_tulip"), (113, 0, 252, "potted_azure_bluet")):
        t.put(x, y + dy, z, s)


# --- the harbour -----------------------------------------------------------------------------------------------------
SEA = 62  # the top layer of its water
SLIP = (119, 125)
JETTY = (112, 114, 471, 494)
HULL_X, HULL_Z = (116, 120), (483, 495)
ABOARD = 489  # the row the plank lies on
AGROUND = -5  # how far the hull comes down with the tide


def floor(t, x, z):
    y = SEA + 1
    while split(t.get(x, y, z))[0] in (AIR, "water", "kelp", "kelp_plant", "seagrass", "tall_seagrass"):
        y -= 1
    return y


def hull(dy=0, sail=False):
    """The party's boat: `{world cell: state}`. Its deck is walked at y 63 + dy."""
    (x0, x1), (z0, z1), m = HULL_X, HULL_Z, (HULL_X[0] + HULL_X[1]) // 2
    out = {}

    def put(x, y, z, s):
        out[(x, y + dy, z)] = s
    for z in range(z0, z1 + 1):
        end = min(z - z0, z1 - z)  # cells from the nearer end
        half = 0 if z == z1 else 1 if z >= z1 - 2 else 2  # sharp to the sea, square to the quay
        if z < z1 - 1:
            put(m, 60, z, "dark_oak_planks")
        for x in range(m - half, m + half + 1):
            edge = abs(x - m) == half
            if half == 2 and edge:
                put(x, 61, z, stair("dark_oak_stairs", "west" if x > m else "east", wet=not dy).replace("bottom", "top"))  # afloat, the sea stands in them
            else:
                put(x, 61, z, "dark_oak_planks")
            put(x, 62, z, "dark_oak_planks" if edge or end == 0 else "spruce_planks")
            if edge or end == 0:
                put(x, 63, z, "spruce_planks" if z > z0 else "dark_oak_planks")
    put(m, 64, z1, fence("dark_oak_fence"))
    for x in (x0, x1):
        put(x, 64, z0, "dark_oak_slab[type=bottom" + DRY)
    for y in range(63, 75):
        put(m, y, z1 - 5, POST)
    for x in range(m - 3, m + 4):
        put(x, 73, z1 - 6, BEAM_X)
    if sail:
        for y in range(66, 73):
            for x in range(m - 3, m + 4):
                put(x, y, z1 - 6, "white_wool")
        put(m, 75, z1 - 5, "red_wool")
    # a thwart, a coil and a crate; the side lies open where the plank comes aboard
    put(m - 1, 63, z0 + 2, "barrel[facing=up,open=false]")
    out[(x0, 63 + dy, ABOARD)] = AIR
    return out


def harbour(t):
    x0, x1 = SLIP
    for i in range(20):  # the slip: a row a step, from the quay's edge down to the floor
        z, y = 470 + i, 63 - i
        deep = max(floor(t, x, z) for x in range(x0, x1 + 1))
        if y <= deep and i:
            break
        for x in range(x0 - 1, x1 + 2):
            kerb = x in (x0 - 1, x1 + 1)
            for b in range(min(floor(t, x, z), y), y):
                t.put(x, b, z, "stone_bricks" if h(1, x, b, z) < 0.7 else "cobblestone")
            t.put(x, y, z, ("polished_andesite" if y == 63 or y > SEA else "stone_bricks") if kerb
                  else stair("stone_brick_stairs", "north", y <= SEA))
        if i:
            for x in range(x0 - 1, x1 + 2):
                for up in range(y + 1, 64):
                    if split(t.get(x, up, z))[0] not in (AIR, "water"):
                        t.put(x, up, z, "water[level=0]" if up <= SEA else AIR)
    for x in (x0 - 1, x1 + 1):
        t.fill(x, 64, 470, x, 64, 470, POST)
    # the jetty over the old steps, and the plank to the boat
    a, b, c, d = JETTY
    for z in range(c, d + 1):
        for x in range(a, b + 1):
            t.put(x, 63, z, "spruce_planks")
        if (z - c) % 5 == 4:
            for x in (a, b):
                for y in range(floor(t, x, z) + 1, 63):
                    t.put(x, y, z, POST)
    for x in (a, b):
        t.put(x, 64, d, fence("spruce_fence"))
        t.put(x, 65, d, lantern(False))
    for (x, y, z), s in hull().items():
        t.put(x, y, z, s)
    t.put(115, 63, ABOARD, "spruce_slab[type=bottom" + DRY)
    # the chain: from the hull down to the floor, and the block its lock is on
    for y in range(56, 62):
        t.put(121, y, 487, chain("y", True))
    for x in (121, 122):
        t.put(x, 55, 487, chain("x", True))
    t.fill(123, 54, 487, 123, 55, 487, "polished_deepslate")
    t.put(123, 56, 487, "iron_block")  # the lock itself, which the story stands here from the start: no water in its cell
    # the bar: a bank of sand and shingle across the mouth, its back just under the water
    for x, z, top in bar():
        for y in range(floor(t, x, z) + 1, min(top, SEA - 1) + 1):
            t.put(x, y, z, "sandstone" if y < top - 1 else silt(x, z))
    # the deep corner east of the slip: sand has drifted up under the quay, so whoever goes over the edge stands where a hand still reaches them
    for x in range(147, 151):
        for y in range(floor(t, x, 474) + 1, 60):
            t.put(x, y, 474, "sandstone" if y < 59 else silt(x, 474))


def silt(x, z):
    return "gravel" if smooth(5, x, z, 5) > 0.55 else "sand"


def bar():
    """`(x, z, height)` of the bank across the harbour's mouth; where it is higher than 61 the tide lays the rest bare."""
    for x in range(88, 152):
        mid = 503 - ((x - 117) / 24) ** 2 * 9 + 2 * smooth(6, x, 0, 9)
        crest = 62.6 + 2.2 * smooth(7, x, 3, 7)
        for z in range(476, 520):
            top = int(crest - max(0, abs(z - mid) - 1.5) * 1.05)
            if top > 54:
                yield x, z, top


# --- the sail over the castle ----------------------------------------------------------------------------------------
MAST = (183, 128)
SAIL = ((177, 186, 129), (189, 197, 129))  # the cells of the sail itself


def castle(c):
    x, z = MAST
    c.fill(x, 179, z, x, 201, z, POST)
    (x0, y0, zs), (x1, y1, _) = SAIL
    for y in (y0 - 1, y1 + 1):
        c.fill(x0 - 1, y, zs, x1 + 1, y, zs, BEAM_X)
        c.put(x, y, z, POST)
    for y in range(y0, y1 + 1):
        for i in range(x0, x1 + 1):
            c.put(i, y, zs, "white_wool")
    c.fill(x, 202, z, x, 203, z, "red_wool")
    for i, bx in enumerate(range(194, 244, 8)):  # banners along the inside of the south wall and of the west
        hang(c, bx, 171, 129, "north", i)
    for i, bz in enumerate(range(94, 128, 8)):
        hang(c, 184, 171, bz, "east", i + 1)
    for bx in (201, 207, 213, 219, 225, 231):
        hang(c, bx, 171, next((z for z in range(96, 84, -1) if c.get(bx, 171, z) != AIR), 0) + 1, "south", bx)


# --- the bell tower ---------------------------------------------------------------------------------------------------
TOWER = (150, 155, 235, 240)  # its inside, which the festival's church keeps shut
ROPE = (153, 238)


def tower(t):
    """A stair round the inside of the walls, from a door off the aisle to the ringing floor under the bells; its rail; the
    rope's upper half, with its lower end gone."""
    x0, x1, z0, z1 = TOWER
    t.fill(x0, 84, z0, x1, 103, z1, AIR)
    t.fill(x1 + 1, 84, 237, x1 + 1, 86, 237, AIR)
    t.put(x1 + 1, 87, 237, "chiseled_tuff_bricks")
    way = ([(x1, z, "south") for z in (238, 239)] + [(x1, z1, None)] + [(x, z1, "west") for x in (154, 153, 152, 151)] + [(x0, z1, None)]
           + [(x0, z, "north") for z in (239, 238, 237, 236)] + [(x0, z0, None)] + [(x, z0, "east") for x in (151, 152, 153, 154)]
           + [(x1, z0, None)] + [(x1, z, "south") for z in (236, 237, 238, 239)] + [(x1, z1, None)] + [(x, z1, "west") for x in (154, 153, 152)])
    y = 83
    for n, (x, z, up) in enumerate(way):
        if up:
            y += 1
            t.put(x, y, z, stair("spruce_stairs", up))
            if y > 84:
                t.put(x, y - 1, z, "spruce_planks")
            a, b = min(max(x, x0 + 1), x1 - 1), min(max(z, z0 + 1), z1 - 1)
            for k in (1, 2):  # two high, so that each post joins the next step's
                if y + k < 104:
                    t.put(a, y + k, b, fence("dark_oak_fence", **({"north": 1, "south": 1} if up in ("north", "south") else {"east": 1, "west": 1})))
        else:
            t.put(x, y, z, "spruce_planks")
            if n > 4 and n < len(way) - 4:
                t.put(x, y - 1, z, lantern(True))
        if y >= 101:  # the hole the stair comes up through, and its rail
            t.put(x, 104, z, stair("spruce_stairs", up) if y == 104 else AIR)
    for x, z, to in ((154, 238, {"south": 1, "east": 1}), (154, 239, {"north": 1, "west": 1}), (153, 239, {"east": 1, "west": 1}), (152, 239, {"east": 1})):
        t.put(x, 105, z, fence("dark_oak_fence", **to))
    # the lamp that stood where the stair now comes up hangs over it from a beam's end
    t.put(x1, 105, z1, AIR)
    t.put(x1, 106, z1, lantern(True))
    t.put(x1, 107, z1, "dark_oak_planks")
    x, z = ROPE
    t.fill(x, 89, z, x, 109, z, chain("y"))


def floors(town, c):
    """The floors over the festival's hidden places, whole, with what stood on each."""
    c.fill(185, 160, 111, 196, 162, 121, "stone")  # the vault under the yard, filled
    c.fill(193, 163, 115, 195, 163, 117, "cobblestone")
    c.fill(193, 162, 115, 195, 162, 117, "dirt")
    c.fill(253, 162, 77, 255, 162, 79, "stone")  # under the grate by the gate: a body slips between its bars, and one block down is a jump out
    for (x, y, z), stands in (((133, 82, 271), "dried_kelp_block"), ((135, 80, 289), "brown_wool"), ((79, 70, 385), "hay_block[axis=z]")):
        town.put(x, y, z, stands)
        town.put(x, y - 1, z, "spruce_planks")


def grounds(town, c):
    """The course each house over a hidden place stands on, and the slope under the castle's west wall."""
    town.again(127, 81, 262, 146, 81, 275)
    town.again(127, 79, 284, 154, 79, 297)
    town.again(75, 69, 382, 94, 69, 399)
    c.again(167, 164, 75, 168, 169, 110)


def pen(town):
    """The post beside the pen's gate, half way down the street, stands unjoined on the gate's side: joined, it left a gap
    between the posts that a body stepping off their tops dropped into and could not leave."""
    joined = town.get(131, 74, 351)
    assert "west=true" in joined, joined
    town.put(131, 74, 351, joined.replace("west=true", "west=false"))


def stowed(town):
    """Casks under the net loft's stair, level with the one at the wall: a body behind the net table steps off them
    onto it, and has no hole between the stair and the table to drop into."""
    for x in (110, 111, 112):
        town.put(x, 68, 421, "barrel[facing=up,open=false]")


def day(town, castle_box):
    grounds(town, castle_box)
    floors(town, castle_box)
    tower(town)
    streets(town)
    pen(town)
    stowed(town)
    square(town)
    nave(town)
    quay(town)
    harbour(town)
    x, y, z = MARKS["pond"]["cat-bench"][0]
    town.put(x, y - 1, z, "dirt")  # grass dies under a slab
    castle(castle_box)
