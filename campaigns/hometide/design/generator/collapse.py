"""What three hundred years under the sea brought down: every building stands to its own broken line, and what is over the
line lies at its foot.

A building is a box and four corner heights: its walls stand as high as the surface through them, ragged, and posts a
little higher. Under the line a roof is its rafters, with a few tiles left on them. Nothing hangs in the air: what has
lost its hold falls too. What fell is heaped where it fell, never in a lane, by a station, or where it would shut a way."""
from cells import AIR, h, pick, smooth, split

# name: ((x0, x1, z0, z1), floor row, (north-west, north-east, south-west, south-east) heights over the floor)
# The main street runs between x 118 and x 126: a house west of it shows its east side, a house east of it its west side.
HOUSES = {
    "bakery": ((105, 116, 263, 274), 81, (13, 4, 9, 2)),
    "bakery-shed": ((99, 104, 264, 272), 81, (2, 5, 3, 5)),
    "apothecary": ((127, 137, 263, 274), 81, (6, 13, 3, 5)),
    "cottage-north": ((105, 114, 283, 290), 79, (5, 8, 3, 6)),
    "cottage-south": ((104, 113, 291, 297), 79, (2, 3, 5, 3)),
    "merchant-front": ((127, 141, 285, 291), 79, (9, 4, 7, 5)),
    "merchant-back": ((142, 150, 285, 296), 79, (5, 14, 8, 13)),
    "weaver": ((127, 137, 307, 318), 77, (4, 10, 11, 15)),
    "weaver-shed": ((138, 145, 307, 317), 77, (5, 2, 3, 1)),
    "townhall": ((95, 113, 330, 339), 75, (12, 4, 15, 9)),
    "tavern": ((128, 141, 328, 341), 75, (11, 6, 4, 3)),
    "smithy": ((97, 108, 351, 361), 73, (8, 6, 4, 8)),
    "smithy-forge": ((109, 117, 351, 359), 73, (6, 6, 8, 6)),
    "chandler": ((103, 117, 374, 383), 71, (8, 4, 1, 5)),
    "cooper": ((129, 148, 374, 382), 71, (8, 5, 6, 2)),
    "fishmonger": ((101, 108, 396, 404), 69, (9, 5, 7, 3)),
    "fishmonger-shop": ((109, 117, 396, 405), 69, (4, 10, 4, 5)),
    "tannery": ((130, 142, 396, 403), 69, (6, 3, 7, 2)),
    "tannery-yard": ((143, 150, 396, 404), 69, (2, 8, 3, 8)),
    "netloft": ((106, 117, 419, 427), 67, (4, 9, 7, 13)),
    "inn": ((92, 105, 229, 244), 83, (15, 13, 9, 5)),
    "inn-wing": ((78, 91, 230, 239), 83, (3, 8, 2, 7)),
    "inn-stable": ((78, 87, 245, 253), 83, (3, 2, 7, 4)),
    "old-school": ((78, 94, 294, 309), 77, (12, 4, 7, 3)),
    "terrace-house": ((79, 90, 318, 328), 75, (4, 9, 3, 7)),
    "harbour-house": ((155, 172, 458, 470), 63, (11, 8, 5, 3)),
    "east-house": ((153, 168, 363, 371), 73, (3, 8, 5, 9)),
    "east-cottage": ((153, 167, 343, 352), 73, (6, 2, 7, 3)),
    "barn-north": ((153, 171, 405, 416), 67, (9, 4, 5, 2)),
    "barn-east": ((204, 223, 410, 421), 67, (3, 6, 8, 4)),
    "terrace-cottage": ((76, 93, 382, 393), 69, (4, 9, 7, 3)),
    "pond-barn": ((211, 223, 365, 376), 73, (8, 3, 5, 3)),
}
# What stood on the square and along the streets is broken the same way, by its own few numbers: (box, floor row, heights).
FESTIVAL = {
    "pergola": ((114, 126, 234, 246), 84, (-1, 13, 12, 4)),
    "stall-flowers": ((115, 119, 229, 231), 83, (2, 5, 1, 4)),
    "stall-pies": ((109, 113, 229, 231), 83, (5, 2, 6, 1)),
    "stall-lanterns": ((132, 136, 252, 254), 83, (1, 5, 3, 5)),
    "stall-fish": ((136, 140, 458, 460), 63, (4, 1, 5, 3)),
    "stage": ((136, 136, 229, 234), 85, (4, 3, 9, 9)),
}
# The great buildings, whose vaults leave their ribs standing: a last number, how far apart the ribs are.
CATHEDRAL = {
    "west-front": ((147, 149, 217, 233), 83, (15, 24, 31, 34), 0),
    "tower": ((148, 157, 234, 241), 83, (38, 27, 33, 25), 0),
    "nave": ((150, 171, 217, 241), 83, (13, 18, 22, 16), 7),
    "crossing": ((172, 184, 216, 242), 83, (17, 30, 14, 22), 6),
    "choir": ((185, 194, 217, 241), 83, (28, 9, 20, 14), 5),
}
CASTLE = {
    "hall": ((199, 234, 71, 88), 172, (17, 8, 5, 13), 6),
    "keep": ((235, 259, 71, 90), 172, (15, 32, 24, 9), 0),
    "west-wall-north": ((181, 183, 97, 105), 163, (18, 18, 7, 6), 0),
    "west-wall-south": ((181, 183, 106, 114), 163, (7, 6, 18, 18), 0),
    "west-tower": ((184, 198, 71, 91), 172, (26, 12, 21, 28), 0),
}
ROOF = ("deepslate_tile", "cracked_deepslate_tiles", "spruce_stairs", "spruce_slab", "dark_oak_stairs", "dark_oak_slab", "oak_stairs", "oak_slab")
LOGS = ("_log", "_wood", "_stem")
DRY = ",waterlogged=false]"
NEXT = [(a, b, c) for a in (-1, 0, 1) for b in (-1, 0, 1) for c in (-1, 0, 1) if abs(a) + abs(b) + abs(c) == 1]
RING = ((-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0))


def line(tag, box, heights, x, z):
    """How high the walls stand in this column."""
    x0, x1, z0, z1 = box
    u, v = min(max((x - x0) / max(1, x1 - x0), 0), 1), min(max((z - z0) / max(1, z1 - z0), 0), 1)
    a, b, c, d = heights
    return ((a * (1 - u) + b * u) * (1 - v) + (c * (1 - u) + d * u) * v
            + 4.0 * (smooth(tag, x, z, 3.6) - 0.5) + 0.7 * (h(tag + 1, x, z) - 0.5))


def chip(state, r):
    """What a block of a wall or a roof is, lying on the ground."""
    n = split(state)[0]
    side = ("north", "south", "east", "west")[int(r * 977) % 4]
    if "deepslate" in n:
        return pick(r, (3, "cobbled_deepslate"), (3, "cracked_deepslate_tiles"), (3, "deepslate_tile_slab[type=bottom" + DRY),
                    (2, "deepslate_tile_stairs[facing=%s,half=bottom,shape=straight,waterlogged=false]" % side))
    if any(k in n for k in LOGS):
        return "%s[axis=%s]" % (n, "x" if r < 0.5 else "z")
    if any(k in n for k in ("planks", "spruce", "oak")):
        wood = "dark_oak" if "dark" in n else "spruce"
        return pick(r, (2, wood + "_planks"), (4, wood + "_slab[type=bottom" + DRY),
                    (2, wood + "_stairs[facing=%s,half=bottom,shape=straight,waterlogged=false]" % side))
    if n in ("calcite", "white_terracotta", "smooth_sandstone", "light_gray_terracotta", "mud_bricks"):
        return pick(r, (4, "packed_mud"), (3, "mud_bricks"), (2, "mud_brick_slab[type=bottom" + DRY), (2, n if n != "smooth_sandstone" else "sandstone"))
    if "brick" in n and "stone" not in n and "tuff" not in n:
        return pick(r, (4, "bricks"), (3, "brick_slab[type=bottom" + DRY), (2, "granite"))
    return pick(r, (4, "cobblestone"), (4, "mossy_cobblestone"), (3, "cobblestone_slab[type=bottom" + DRY), (2, "tuff"),
                (1, "stone_brick_stairs[facing=%s,half=bottom,shape=straight,waterlogged=false]" % side))


class Collapse:
    def __init__(self, box, keep, thin, full, lane, holds=(), aloft=()):
        """`holds`: boxes of cells, corner to corner, that stay as they are whatever comes down round them; `aloft`: those of
        them that no rubble may make a way up to."""
        self.w, self.keep, self.thin, self.full, self.lane, self.holds = box, keep, thin, full, lane, holds
        self.near = {(x + a, z + b) for x, y, z in keep for a in (-1, 0, 1) for b in (-1, 0, 1)}
        self.near |= {(x, z) for (a, _, b), (c, _, d) in aloft for x in range(a - 3, c + 4) for z in range(b - 3, d + 4)}

    def held(self, x, y, z):
        return (x, y, z) in self.keep or any(a <= x <= d and b <= y <= e and c <= z <= f for (a, b, c), (d, e, f) in self.holds)

    def bring_down(self, houses, tag):
        """`houses`: what stands to a broken line, and falls."""
        for i, (name, (box, floor, heights, *ribs)) in enumerate(sorted(houses.items())):
            lost = self.fell(tag + 7 * i, box, floor, heights, *ribs)
            self.heap(tag + 7 * i, box, floor, lost)

    def fell(self, tag, box, y0, heights, ribs=0):
        """Takes away what is over the line; answers what it was, by column."""
        w, (x0, x1, z0, z1), lost = self.w, box, {}
        under, high = [], y0 + 46
        for x in range(x0 - 1, x1 + 2):
            for z in range(z0 - 1, z1 + 2):
                top = y0 + line(tag, box, heights, x, z)
                if ribs and x % ribs == 0:
                    top += 9 + 12 * h(tag + 11, x)
                post = top + 1 + 2.6 * h(tag + 2, x, z)
                for y in range(y0 + 2, high):
                    s = w.get(x, y, z)
                    if s == AIR or "leaves" in s and "azalea" not in s or self.held(x, y, z):
                        continue
                    n, p = split(s)
                    if n.startswith(ROOF) and y >= y0 + 4:
                        new = self.rafter(tag, x, y, z, n, p) if y <= top + 1 else AIR
                    elif any(k in n for k in LOGS) and "axis=y" in p:
                        new = s if y <= post else AIR
                    else:
                        new = s if y <= top else AIR
                    if new.startswith(("dark_oak_stairs", "spruce_stairs", "oak_stairs")) and n.startswith(ROOF):
                        under.append((x, y - 1, z))
                    if new != s:
                        w.put(x, y, z, new)
                        if new == AIR and not self.thin(s):
                            lost.setdefault((x, z), []).append(s)
        for x, y, z in under:  # a rafter is a whole timber, not a row of steps that touch by their corners
            if w.get(x, y, z) == AIR and not self.held(x, y, z):
                w.put(x, y, z, "dark_oak_slab[type=top" + DRY)
        self.loosen(box, y0, high, lost)
        return lost

    def rafter(self, tag, x, y, z, n, p):
        """A roof under the line: here and there its tiles, else every third row of what they lay on."""
        along = z if "facing=east" in p or "facing=west" in p else x
        if smooth(tag + 3, x, z, 2.8) > 0.72:
            return n + p
        if "stairs" in n:
            return ("dark_oak_stairs" if "deepslate" in n else n) + p if along % 3 == 0 else AIR
        return ("dark_oak_slab" + p if "slab" in n else "dark_oak_planks") if h(tag + 4, x, z) < 0.7 else AIR

    def loosen(self, box, y0, high, lost):
        """What hangs on nothing falls: a cell holds by a face to one that holds."""
        w, (x0, x1, z0, z1) = self.w, box
        cells = {(x, y, z) for x in range(x0 - 1, x1 + 2) for z in range(z0 - 1, z1 + 2) for y in range(y0 + 1, high)
                 if w.get(x, y, z) != AIR and not self.thin(w.get(x, y, z))}
        todo = [c for c in cells if c[1] <= y0 + 1 or self.held(*c)]
        firm = set(todo)
        for x, y, z in todo:
            for a, b, c in NEXT:
                n = (x + a, y + b, z + c)
                if n in cells and n not in firm:
                    firm.add(n)
                    todo.append(n)
        for x, y, z in cells - firm:
            lost.setdefault((x, z), []).append(w.get(x, y, z))
            w.put(x, y, z, AIR)

    def ground(self, x, y0, z):
        """The row a body's feet are in, near the floor, or None where there is no such row."""
        w = self.w
        for y in range(y0 + 3, y0 - 3, -1):
            if self.full(w.get(x, y - 1, z)):
                return y if w.get(x, y, z) == AIR or self.thin(w.get(x, y, z)) else None
        return None

    def shuts(self, x, y, z):
        """Whether a block here would part the ways on its two sides."""
        free = [any(self.passes(x + a, y + d, z + b) for d in (-1, 0, 1)) for a, b in RING]
        return sum(free[i] and not free[i - 1] for i in range(8)) > 1

    def passes(self, x, y, z):
        g = self.w.get
        return self.thin(g(x, y, z)) and self.thin(g(x, y + 1, z)) and not self.thin(g(x, y - 1, z))

    def heap(self, tag, box, y0, lost):
        if not lost:
            return
        w, (x0, x1, z0, z1) = self.w, box
        rows = []
        for x in range(x0 - 3, x1 + 4):
            for z in range(z0 - 3, z1 + 4):
                fell = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if (x + a, z + b) in lost]
                much = sum(len(lost[(x + a, z + b)]) / (1 + abs(a) + abs(b)) for a, b in fell) / 9
                deep = 0.42 * much + 2.6 * (smooth(tag + 5, x, z, 2.4) - 0.52) + 0.7 * (h(tag + 6, x, z) - 0.5)
                rows.append((deep, x, z, fell))
        for deep, x, z, fell in sorted(rows, reverse=True):
            y = self.ground(x, y0, z)
            if deep < 0.5 or not fell or y is None or self.lane(x, z) or (x, z) in self.near:
                continue
            inside = x0 <= x <= x1 and z0 <= z <= z1
            for k in range(min(int(deep + 0.5), 3 if inside else 2)):
                c = (x, y + k, z)
                if self.held(*c) or w.get(*c) != AIR and not self.thin(w.get(*c)) or not k and self.shuts(*c):
                    break
                a, b = fell[int(h(tag + 8, *c) * len(fell))]
                of = lost[(x + a, z + b)]
                s = chip(of[int(h(tag + 9, *c) * len(of))], h(tag + 10, *c))
                w.put(*c, s)
                if "slab" in s or "stairs" in s:
                    break
        self.beams(tag, box, y0, lost)

    def beams(self, tag, box, y0, lost):
        """Timbers of the roof, one end on the floor and the other on whatever still stands."""
        w, (x0, x1, z0, z1) = self.w, box
        wood = next((split(s)[0] for c in sorted(lost) for s in lost[c] if any(k in s for k in LOGS)), "dark_oak_log")
        for i in range(2 + (x1 - x0) * (z1 - z0) // 60):
            for k in range(12):
                r = [h(tag + 20 + i, k, j) for j in range(5)]
                x, z = x0 + 1 + int(r[0] * (x1 - x0 - 1)), z0 + 1 + int(r[1] * (z1 - z0 - 1))
                dx, dz = ((1, 0), (-1, 0), (0, 1), (0, -1))[int(r[2] * 4)]
                y, long = self.ground(x, y0, z), 4 + int(r[3] * 3)
                if y is None or self.lane(x, z) or (x, z) in self.near:
                    continue
                run = [(x + dx * j, y + j, z + dz * j) for j in range(long)]
                if all(w.holds(*c) and w.get(*c) == AIR and not self.held(*c) and not self.lane(c[0], c[2]) for c in run) and not self.shuts(*run[0]):
                    for c in run:
                        w.put(*c, "%s[axis=%s]" % (wood, "x" if dx else "z"))
                    break
