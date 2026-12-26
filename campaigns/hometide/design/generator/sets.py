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


def later(t):
    return {**carried(t, *QUAY), **carried(t, *YARD)}


def dawn():
    hull = dress.hull(sail=True)
    out = {(x - 8, y, z + 151): s for (x, y, z), s in hull.items() if s != AIR}
    out.update({(x + 8, y, 2 * 489 - z + 145): s for (x, y, z), s in hull.items() if s != AIR})  # the other, bow to bow
    return out
