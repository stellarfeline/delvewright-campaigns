"""The endings' own sets, out in the open sea where nobody rows: the quay a year later, the smithy's yard beside it, and
two boats at dawn. The quay, the yard and the boats are the day's own, cell for cell, carried over; each is a batch the
ending that shows it lays."""
import dress
from cells import AIR, split
from ruin import full

QUAY = ((94, 61, 412), (143, 92, 497)), (99, 0, 145)  # the box of the town it is cut from, and how far it is carried
YARD = ((90, 71, 344), (119, 92, 363)), (60, -10, 256)
SEA = {"water", "kelp", "kelp_plant", "seagrass", "tall_seagrass"}
FIRM = {"sand": "sandstone", "gravel": "andesite"}  # nothing under a set holds up what falls


def carried(t, box, by):
    (x0, y0, z0), (x1, y1, z1) = box
    out = {}
    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            for z in range(z0, z1 + 1):
                s = t.get(x, y, z)
                if s == AIR or split(s)[0] in SEA:
                    continue
                if all(full(t.get(x + a, y + b, z + c)) for a, b, c in (
                        (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))):
                    continue
                out[(x + by[0], y + by[1], z + by[2])] = FIRM.get(s, s)
    return out


# What closes the later quay, so that nobody walks off the end of the set: one rail behind the party and one to each side,
# in the town's own cells. The side rails run down into the water.
NORTH, WEST, EAST, SHORE = 451, 99, 139, 475


def rail(t):
    """A festival fence with a lantern on every sixth post. Where the ground steps, the lower post is as high as its neighbour."""
    line = [(WEST, z) for z in range(SHORE, NORTH, -1)] + [(x, NORTH) for x in range(WEST, EAST + 1)] + [(EAST, z) for z in range(NORTH + 1, SHORE + 1)]
    free = lambda c: not full(t.get(*c))
    foot = [next(y for y in range(72, 40, -1) if not free((x, y - 1, z))) for x, z in line]
    posts = {(x, y, z) for i, (x, z) in enumerate(line) for y in range(foot[i], max(foot[max(i - 1, 0):i + 2]) + 1) if free((x, y, z))}
    out = {}
    for x, y, z in posts:
        joins = ["%s=%s" % (k, str((x + a, y, z + c) in posts).lower()) for k, a, c in (("east", 1, 0), ("north", 0, -1), ("south", 0, 1))]
        out[(x, y, z)] = "spruce_fence[%s,waterlogged=%s,west=%s]" % (
            ",".join(joins), str(split(t.get(x, y, z))[0] in SEA).lower(), str((x - 1, y, z) in posts).lower())
    for x, z in line[3::6]:
        top = max(y for a, y, c in posts if (a, c) == (x, z)) + 1 if any((a, c) == (x, z) for a, _, c in posts) else None
        if top and t.get(x, top, z) == AIR:
            out[(x, top, z)] = "lantern[hanging=false,waterlogged=false]"
    dx, dy, dz = QUAY[1]
    return {(x + dx, y + dy, z + dz): s for (x, y, z), s in out.items()}


def within():
    """Where a body is still on the later quay: behind the rail, and well out to sea."""
    dx, _, dz = QUAY[1]
    return "x=%d,y=30,z=%d,dx=%d,dy=120,dz=%d" % (WEST + dx - 8, NORTH + dz - 1, EAST - WEST + 16, 70)


def later(t):
    return {**carried(t, *QUAY), **carried(t, *YARD), **rail(t)}


def dawn():
    hull = dress.hull(sail=True)
    out = {(x - 8, y, z + 151): s for (x, y, z), s in hull.items() if s != AIR}
    out.update({(x + 8, y, 2 * 489 - z + 145): s for (x, y, z), s in hull.items() if s != AIR})  # the other, bow to bow
    return out
