"""What the day has standing that the festival's town did not: the street lamps' posts, the casks' beds, the slip and the
jetty, the party's boat and its chain, the bar at the harbour's mouth, the board and the chairs on the quay, and the
sail over the castle. The long table and its lamp are `table.py`'s."""
from cells import AIR, h, smooth, split
from marks import CASKS, LAMPS, walk

POST = "stripped_dark_oak_log[axis=y]"
BEAM_X, BEAM_Z = "stripped_dark_oak_log[axis=x]", "stripped_dark_oak_log[axis=z]"
DRY = ",waterlogged=false]"
WOOLS = ("red_wool", "yellow_wool", "light_blue_wool", "white_wool")


def stair(kind, facing, wet=False):
    return "%s[facing=%s,half=bottom,shape=straight,waterlogged=%s]" % (kind, facing, "true" if wet else "false")


def fence(kind, wet=False, **to):
    return kind + "[" + ",".join("%s=%s" % (k, "true" if to.get(k) else "false") for k in (
        "east", "north", "south", "waterlogged", "west")).replace("waterlogged=false", "waterlogged=" + ("true" if wet else "false")) + "]"


def chain(axis, wet=False):
    return "iron_chain[axis=%s,waterlogged=%s]" % (axis, "true" if wet else "false")


def lantern(hung, kind="lantern", wet=False):
    return "%s[hanging=%s,waterlogged=%s]" % (kind, "true" if hung else "false", "true" if wet else "false")


def streets(t):
    """The lamps' posts and beams, hung with pennants; no lamp yet. The casks' beds, and their way swept."""
    for n, ((x, z), (wx, wz)) in LAMPS.items():
        y = walk(z)
        if n >= 3:
            for px in (118, 126):
                t.fill(px, y, z, px, y + 7, z, POST)
            t.fill(118, y + 8, z, 126, y + 8, z, BEAM_X)
            for i, px in enumerate((119, 120, 124, 125)):
                t.put(px, y + 7, z, WOOLS[(i + n) % 4])
            wy = walk(wz)
            t.fill(118, wy, wz, 118, wy + 1, wz, fence("dark_oak_fence"))
            t.fill(wx, wy, wz, wx, wy + 1, wz, AIR)
        elif n == 1:
            t.fill(x, y, 462, x, y + 7, 462, POST)
            t.fill(x, y + 8, 462, x, y + 8, z, BEAM_Z)
            t.put(x, y + 7, 463, fence("dark_oak_fence", north=1))
            t.put(x, y + 7, 465, WOOLS[0])
        else:
            t.fill(115, y, z, 115, y + 7, z, POST)
            t.fill(115, y + 8, z, x, y + 8, z, BEAM_X)
            t.put(116, y + 7, z, fence("dark_oak_fence", west=1))
            t.put(118, y + 7, z, WOOLS[2])
    for x, z in CASKS.values():
        y = walk(z)
        t.fill(x - 1, y, z - 1, x + 1, y + 3, z + 2, AIR)
    t.fill(118, walk(338), 338, 119, walk(338) + 3, 339, AIR)
    t.fill(125, walk(338), 338, 127, walk(338) + 3, 339, AIR)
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
                put(x, 61, z, stair("dark_oak_stairs", "west" if x > m else "east").replace("bottom", "top"))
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
    # the bar: a bank of sand and shingle across the mouth, its back just under the water
    for x, z, top in bar():
        for y in range(floor(t, x, z) + 1, min(top, SEA - 1) + 1):
            t.put(x, y, z, "sandstone" if y < top - 1 else silt(x, z))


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
    for (x, y, z), stands in (((133, 82, 271), "dried_kelp_block"), ((135, 80, 289), "brown_wool"), ((79, 70, 385), "hay_block[axis=z]")):
        town.put(x, y, z, stands)
        town.put(x, y - 1, z, "spruce_planks")


def grounds(town, c):
    """The course each house over a hidden place stands on, and the slope under the castle's west wall."""
    town.again(127, 81, 262, 146, 81, 275)
    town.again(127, 79, 284, 154, 79, 297)
    town.again(75, 69, 382, 94, 69, 399)
    c.again(167, 164, 75, 168, 169, 110)


def day(town, castle_box):
    grounds(town, castle_box)
    floors(town, castle_box)
    tower(town)
    streets(town)
    quay(town)
    harbour(town)
    castle(castle_box)
