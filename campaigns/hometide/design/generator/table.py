"""The long table in the square, under its lamp: laid once, and there by day and by night.

It runs west to east down the middle of the square, under a pergola (`dress.py`), its head under the cathedral's front. Four places are left open in
its middle row: a party can only be set down where the shipped world has floor (DW1141). The runner is laid over them as the first
of the party comes onto the square (`COVERED`), so that the table carries whoever walks on it by day, and taken up as the party is
laid there (`OPEN`). The turn sinks them, and holds whoever is in them. Cells are the world's."""
from cells import AIR
from marks import MARKS

SQUARE = MARKS["square"]
BASE = SQUARE["table"][0]              # the mark everything loose on the table is placed from
WALK, TOP, MID = 84, 85, 240
TABLE = (114, 131, 239, 241)           # x0, x1, z0, z1
PLACES = (116, 119)                    # the party's four, in the middle row
LAMP_X, CORD_X = SQUARE["table-lamp"][0][0], SQUARE["table-cord"][0][0]
BEAM = SQUARE["table-lamp"][0][1] + 1  # the row the lamp and its cord hang from
POSTS = (235, 245)                     # the rows of the pergola's posts
NORTH, SOUTH = 237, 243
SEATS = [(x, NORTH) for x in (117, 122, 125, 128, 131)] + [(x, SOUTH) for x in (114, 117, 122, 125, 128, 131)]
CHAIR = (114, NORTH)                   # the party's own chair, at the foot of the table
CANDLES = "white_candle[candles=%d,lit=true,waterlogged=false]"
SETTINGS = {(115, 241): CANDLES % 2, (121, 241): "potted_poppy", (123, 241): CANDLES % 3, (126, 241): "potted_cornflower",
            (129, 241): CANDLES % 2, (131, 239): "potted_azure_bluet", (130, 239): CANDLES % 1, (124, 239): CANDLES % 1,
            (115, 239): CANDLES % 4, (120, 239): CANDLES % 4, (114, 240): "potted_red_tulip", (126, 240): "cake[bites=0]",
            (127, 240): CANDLES % 3, (128, 241): "decorated_pot[cracked=false,facing=north,waterlogged=false]",
            (129, 240): "potted_pink_tulip", (130, 240): "cake[bites=2]", (131, 241): CANDLES % 4, (114, 239): CANDLES % 1}  # either side of the party, so that who leans over them has a face
# The harvest, heaped on both sides of the four places, so that the row itself is the only floor near its mark: a party is
# set down on the nearest floor there is, which else is the table's top (a candle or a pot is no wall to that rule).
# Cleared when the party is laid there.
CROWDED = {(117, 239): "pumpkin", (118, 239): "melon", (119, 239): "jack_o_lantern[facing=north]",
           (117, 241): "jack_o_lantern[facing=south]", (118, 241): "pumpkin", (119, 241): "melon"}
SETTINGS.update(CROWDED)
CLOTH, RUNNER = "white_wool", "red_wool"
DARK = (112, 75, 236)                  # the middle of a sealed black box under the paving: a shot in it is a black screen


def chair(z):
    return "dark_oak_stairs[facing=%s,half=bottom,shape=straight,waterlogged=false]" % ("north" if z < MID else "south")


def fills():
    """`(low corner, high corner, block)` in order; `None` clears."""
    x0, x1, z0, z1 = TABLE
    out = [((109, WALK, 231), (135, 95, 252), None),
           ((x0, WALK, z0), (x1, WALK, z1), CLOTH), ((x0, WALK, MID), (x1, WALK, MID), RUNNER),
            ((PLACES[0], WALK, MID), (PLACES[1], WALK, MID), None)]
    out += [((x, WALK, z), (x, WALK, z), chair(z)) for x, z in SEATS + [CHAIR]]
    out += [((x, TOP, z), (x, TOP, z), block) for (x, z), block in SETTINGS.items()]
    out += [((LAMP_X, BEAM, POSTS[0]), (LAMP_X, BEAM, POSTS[1]), "stripped_dark_oak_log[axis=z]"),
            ((CORD_X, TOP + 2, MID), (CORD_X, BEAM, MID), "iron_chain[axis=y,waterlogged=false]")]
    # the weapon rack: two rails between two posts; the weapons hang on the upper, each in its own cell `rack-1..4`
    (x0, _, z), x1 = SQUARE["rack-1"][0], SQUARE["rack-4"][0][0]
    low, back = WALK, z
    rail = "dark_oak_fence[east=%s,north=false,south=false,waterlogged=false,west=%s]"
    out += [((x, low + h, back), (x, low + h, back), rail % (str(x <= x1).lower(), str(x >= x0).lower())) for h in (0, 1) for x in range(x0 - 1, x1 + 2)]
    x, y, z = DARK
    out += [((x - 3, y - 3, z - 3), (x + 3, y + 3, z + 3), "black_concrete"), ((x - 2, y - 2, z - 2), (x + 2, y + 2, z + 2), None)]
    return out


def lay(t):
    """The same, as cells of the town's box: what the day's dress and the ruin are worked out over."""
    for lo, hi, block in fills():
        t.fill(*lo, *hi, block or AIR)


def batch():
    frame, edits = {"kind": "anchor-relative", "anchor": "anchor/table"}, []
    for n, (lo, hi, block) in enumerate(fills()):
        name = "region/part-%d" % n
        edits.append({"verb": "select", "name": name, "shape": {
            "kind": "box", "frame": frame, "min": [a - b for a, b in zip(lo, BASE)], "max": [a - b for a, b in zip(hi, BASE)]}})
        edits.append({"verb": "fill", "region": name, "recipe": {"blocks": [{"block": "minecraft:" + block, "weight": 1.0}]}}
                     if block else {"verb": "carve", "region": name})
    return {"id": "batch/the-long-table", "area": "area/site", "edits": edits,
            "note": "The long table in the square, its chairs, the beam its lamp hangs from, and the black box under the paving."}


def places(id, edit, note, up=(WALK, WALK), out=(MID, MID), xs=PLACES):
    """One edit over the party's places: the rows `up` and the depths `out` it reaches."""
    lo, hi = ([x - BASE[0], y - BASE[1], z - BASE[2]] for x, y, z in zip(xs, up, out))
    return {"id": "batch/places-" + id, "area": "area/site", "applied": "by-effect", "note": note, "edits": [
        {"verb": "select", "name": "region/places", "shape": {"kind": "box", "frame": {"kind": "anchor-relative", "anchor": "anchor/table"},
                                                             "min": lo, "max": hi}}, {**edit, "region": "region/places"}]}


CARVE = {"verb": "carve"}


def by_effect():
    return [places("covered", {"verb": "fill", "recipe": {"blocks": [{"block": "minecraft:" + RUNNER, "weight": 1.0}]}}, "The runner over the party's four places."),
            places("open", CARVE, "The party's four places, open again."),
            places("cleared", CARVE, "The harvest round the places is gone: the party is laid there itself.", (TOP, TOP), (MID - 1, MID + 1), (min(CROWDED)[0], max(CROWDED)[0])),
            places("free", CARVE, "The ropes have burnt through, and the south side of the table with them.", (WALK, WALK), (MID, MID + 1))]


COVERED, OPEN, CLEARED, FREE = ({"type": "apply-edits", "batch": "batch/places-" + n} for n in ("covered", "open", "cleared", "free"))


def mark(x, y, z):
    """A cell of the square, from the table's mark."""
    return {"anchor": "anchor/table", "offset": [x - BASE[0], y - BASE[1], z - BASE[2]]}


def at(x, y, z):
    """A point of the world as a function writes it, from the middle of the table mark's cell."""
    d = (x - BASE[0] - 0.5, y - BASE[1], z - BASE[2] - 0.5)
    return " ".join("~" + ("%g" % round(v, 3) if round(v, 3) else "") for v in d)


def shot(seconds, path, look, subject="landscape"):
    return {"seconds": seconds, "path": [mark(*p) for p in path], "look_at": mark(*look), "subject": subject}


def black(seconds):
    x, y, z = DARK
    return shot(seconds, [(x - 1, y, z)], (x + 1, y, z))
