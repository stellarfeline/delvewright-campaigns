"""The stations: every cell the story's packages stand something on or send a body to.

One table, in world cells. A station belongs to one place of the site; `pieces.py` writes it into that place's piece and
`site_plan.py` into the graph. The y of a cell is the one a body's feet are in. Streets run north to south, downhill to
the sea; `+x` is east."""

# place: {station: (cell, facing, what it is)}
MARKS = {
    "square": {
        # The long table runs west to east, x 114..131, z 239..241, its top at y 85; the party lies in x 116..119.
        "node-square": (None, None, "the festival's own mark: its batches are laid out from it"),
        "table": ((118, 85, 240), "east", "the top of the long table over the party's four places"),
        "table-head": ((133, 84, 240), "west", "the head of the table, under the cathedral's front"),
        "table-lamp": ((120, 91, 240), "south", "where the lamp over the long table hangs"),
        "table-winch": ((117, 84, 246), "north", "the winch of that lamp, on the post south of the table"),
        "table-cord": ((119, 86, 240), "west", "the end of its cord, over the party's own places: each of them reaches it from where they are tied"),
        "maren-seat": ((112, 84, 238), "east", "Maren's place at the foot of the table, by day and all night"),
        "fire-square": ((110, 84, 245), "south", "the night's first fire"),
        "list-square": ((110, 84, 248), "north", "the guest list beside it"),
        "rack-1": ((126, 85, 250), "north", "the weapon rack: the lamplighter's spear"),
        "rack-2": ((127, 85, 250), "north", "the weapon rack: the ferryman's great axe"),
        "rack-3": ((128, 85, 250), "north", "the weapon rack: the cook's cleaver and shield"),
        "rack-4": ((129, 85, 250), "north", "the weapon rack: the piper's crossbow"),
    },
    "cathedral": {
        "bell-rope": ((153, 84, 238), "west", "the foot of the bell tower, where the ropes come down"),
        "tower-key": ((151, 105, 239), "west", "beside the bells, at the top of the tower's stair"),
    },
    "smithy": {
        "forge-anvil": (None, None, "Torvald's grindstone, where the festival's second anvil was"),
        "treadle": ((113, 74, 355), "east", "the treadle beside Torvald's grindstone"),
    },
    "street-1": {}, "street-4": {}, "street-5": {}, "street-6": {}, "street-7": {}, "street-8": {},
    "quay": {
        "quay-board": ((113, 64, 460), "south", "the notice board: whose sail it is, and who has the key"),
        "chair-1": ((105, 64, 460), "south", "the first of four chairs against the quay's wall, facing the harbour"),
        "chair-seat": ((105, 65, 460), "south", "on the seat of the first chair: where a body on it stands"),
        "chair-2": ((106, 64, 460), "south", "the second chair"),
        "chair-3": ((107, 64, 460), "south", "the third chair"),
        "chair-4": ((108, 64, 460), "south", "the fourth chair"),
        "fire-quay": ((128, 64, 461), "south", "the night's last fire"),
        "spawn": ((122, 64, 468), "north", "where the party comes ashore, at the head of the slip"),
        "list-quay": ((130, 64, 461), "south", "the guest list beside it"),
    },
    # The harbour of the story is the cove before the quay. By day it is full to y 62.
    "bay": {
        "boat": ((118, 63, 489), "west", "the deck of the party's boat, at the end of its jetty"),
        "boat-aground": ((118, 58, 489), "west", "the same deck when the tide is out"),
        "lock": ((123, 56, 487), "north", "the lock on the harbour floor, on the chain beside the boat"),
        "at-the-lock": ((122, 56, 483), "south", "the mud before the lock, up from the last of the water, where whoever carries the sail stands with it"),
        "guest-stand": ((128, 55, 493), "north", "where the Guest of Honour stands and waits"),
        "guest-shore": ((135, 63, 472), "west", "the harbour's shore, dry in both tides: where the Guest's body is seated"),
        "harbour-floor": ((122, 57, 478), "south", "the harbour floor at the foot of the slip, clear of the boat's bow"),
    },
    "castle": {
        "sail": ((185, 179, 129), "north", "the foot of the mast on the south-west tower, where the sail is made fast"),
        "fire-castle": ((196, 164, 112), "west", "a fire in the castle yard"),
        "list-castle": ((196, 164, 115), "west", "the guest list beside it"),
        "cat-blanket": ((206, 164, 116), "north", "the red blanket: folded, and then spread round this cell"),
        "cat-slab": ((208, 164, 116), "west", "the bare stone beside it, where she sits"),
        "stop-courtyard": (None, None, "the castle yard before the well"),
    },
    "road-23": {
        "fire-road": ((121, 124, 134), "east", "a fire half way up the castle road"),
        "list-road": ((121, 124, 137), "east", "the guest list beside it"),
    },
    "pond": {
        "cat-spot": (None, None, "where the cat lies"),
        "cat-sheet": ((186, 74, 372), "west", "the bedsheet on its line, between her and the sun"),
        "cat-bench": ((182, 74, 374), "south", "the bench beside her: whatever is laid on it goes over the edge"),
    },
    # Sets, out past the shoals where nobody rows: laid by the endings that show them (`sets.py`).
    "shoals": {
        "later-stand": ((221, 64, 607), "south", "a year later: where the party stands on the quay"),
        "later-guest": ((221, 65, 612), "north", "a year later: the first of the new guests, just off the boat; the mark is at her chest"),
        "later-boat": ((217, 63, 634), "north", "a year later: the deck of the boat they came in"),
        "later-grindstone": ((172, 64, 611), "south", "a year later: the grindstone before the smithy"),
        "later-yard": ((172, 64, 613), "north", "a year later: where the new guest stands to sharpen"),
        "dawn-boat": ((110, 63, 640), "east", "dawn, open sea: the deck of the party's boat"),
        "dawn-other": ((126, 63, 634), "west", "dawn, open sea: the deck of the boat coming the other way"),
    },
}

X = 122  # the main street's middle column
STREETS = {9: (437, 66), 8: (415, 68), 7: (393, 70), 6: (371, 72), 5: (349, 74), 4: (327, 76), 3: (305, 78),
           2: (283, 80), 1: (261, 82)}  # street: (first row of its piece, walk plane)


def walk(z):
    """The main street's walk plane at row `z`, down its middle."""
    if z >= 456:
        return 64
    if z == 455:
        return 65
    for i in range(9, 0, -1):  # a flight drops one at two neighbouring rows, three and four above its foot
        top, y = STREETS[i]
        if z >= top - 3:
            return y
        if z == top - 4:
            return y + 1
    return 82


# The street lamps: the cell under each lamp, and its winch. A lamp hangs HOOK above the cell; its light box is
# (4, 3, 4) either way. The dish under a lamp lies two rows uphill, so that what follows it from the sea stops in the light.
# By night most of what walks comes up from the sea, and whoever falls back does so up the street: winch and cord stand on the town's side of
# their lamp. Lamp 4 alone has them below it: Hanne and hers get up in the street above, behind a party that has gone down past it.
LAMPS = {1: ((133, 467), (133, 461)), 2: ((120, 467), (115, 461)), 3: ((X, 424), (119, 419)),
         4: ((X, 379), (119, 384)), 5: ((X, 357), (119, 351))}
HOOK = 7
# The casks: where each stands wedged at the top of its run. The wedge is two rows downhill.
# There is never more than one wedge under a barrel: the board that lies ready by day is gone once it is in, and the wedge that holds the
# barrel, close under it, is there from that moment and not before (`devices.wedge`).
CASKS = {1: (119, 339), 2: (125, 339), 3: (119, 335), 4: (119, 272), 5: (125, 272), 6: (119, 268)}


# The rope's posts: the first is over the winch, by the end of cask 2 or 5, and hauls it; the other hauls the two of the far side.
POSTS = {"low": ((127, 337), (117, 333)), "high": ((127, 270), (117, 266))}
POST_HEIGHT = 3


# Stations whose own blocks are not laid yet stand here until they are: the same names, on ground a body can reach.
MEANWHILE = {}


def _street(z):
    return "quay" if z >= 459 else next("street-%d" % i for i in range(9, 0, -1) if z >= STREETS[i][0])


for _n, ((_x, _z), (_wx, _wz)) in LAMPS.items():
    MARKS[_street(_z)].update({
        "lamp-%d" % _n: ((_x, walk(_z), _z), "south", "under street lamp %d, which hangs %d above" % (_n, HOOK)),
        "winch-%d" % _n: ((_wx, walk(_wz), _wz), "south", "the winch of street lamp %d" % _n),
        "dish-%d" % _n: ((_x, walk(_z - 2), _z - 2), "south", "a place for a dish under street lamp %d" % _n)})
for _n, (_x, _z) in CASKS.items():
    MARKS[_street(_z)]["cask-%d" % _n] = ((_x, walk(_z), _z), "south", "cask %d, wedged at the top of its run" % _n)
MARKS["street-7"].update({
    "fire-street": ((118, 70, 400), "east", "a fire half way down the main street"),
    "list-street": ((118, 70, 403), "east", "the guest list beside it")})

# --- the day's own stations (day.py) -------------------------------------------
MARKS.update({"bakery": {
    "cook-stew": ((115, 83, 267), "west", "the stew pot, on the bakery's counter by the window"),
    "cook-cakes": ((112, 83, 270), "west", "the tray of pumpkin cakes"),
}, "cooper": {
    "cat-door": ((144, 72, 380), "south", "the cooper's front door: she wants it open, and she wants it shut"),
}, "chandler": {
    "rope-locker": ((114, 72, 380), "north", "the chandler's rope locker"),
}, "lighthouse": {
    "lens": ((199, 100, 483), "east", "the crank that turns the lighthouse's lens"),
}, "street-2": {
    "heave-2": ((127, 80, 286), "north", "the winch at the foot of the second pull"),
    "shoulder-2": ((124, 80, 286), "north", "beside them: where a shoulder goes under a cask"),
    "rain-barrel": ((118, 80, 294), "east", "a rain barrel, where the bell rope is not"),
}})
MARKS["street-5"]["heave-1"] = (127, 74, 352), "north", "the winch at the foot of the first pull"
MARKS["street-4"]["wedge-day-1"] = (125, 76, 341), "south", "the wedge that holds the first pull's cask"
MARKS["street-1"]["wedge-day-2"] = (125, 82, 274), "south", "the wedge that holds the second pull's cask"
MARKS["quay"]["oil-can"] = (118, 64, 460), "south", "the lighthouse's oil can"
MARKS["square"].update({
    "mat-1": ((122, 85, 239), "north", "a place on the long table: the chicken's"),
    "mat-2": ((125, 85, 239), "north", "a place on the long table: the stew's"),
    "mat-3": ((128, 85, 239), "north", "a place on the long table: the cakes'"),
})

# --- the night's own stations (night.py, devices.py) -----------------------------
# A cask rolls down the middle of the street. Every third row of its run is a mark, and strikes the street's whole width.
RUNS = {"high": (274, 305), "low": (341, 372)}  # casks 4 to 6, casks 1 to 3: the rows its blows fall on, first and last
LANES = {1: 121, 2: 123, 3: 122, 4: 121, 5: 123, 6: 122}
ROLLS = {k: list(range(a, b + 1, 3)) for k, (a, b) in RUNS.items()}


def _in_street(z):
    """The street's piece that holds row `z`: a street, or the flight above it."""
    for i in range(9, 0, -1):
        if z >= STREETS[i][0]:
            return "street-%d" % i
        if z >= STREETS[i][0] - 7:
            return "flight-%d" % i
    return "street-1"


def _mark(name, cell, facing, note, place=None):
    MARKS.setdefault(place or _in_street(cell[2]), {})[name] = (cell, facing, note)


for _k, _rows in ROLLS.items():
    for _n, _z in enumerate(_rows):
        _mark("roll-%s-%d" % (_k, _n), (X, walk(_z), _z), "south", "where a cask strikes on its way down")
for _n, (_x, _z) in {n: (x, z + 1) for n, (x, z) in CASKS.items()}.items():
    _mark("wedge-%d" % _n, (_x, walk(_z), _z), "south", "the wedge that lets cask %d go at night" % _n)
for _n, (_x, _z) in {1: (134, 461), 2: (116, 461), 3: (120, 419), 4: (120, 384), 5: (120, 351)}.items():
    _mark("cord-%d" % _n, (_x, walk(_z), _z), "south", "the cord of street lamp %d, beside its winch" % _n,
          "quay" if _n < 3 else None)
for _name, _z, _note in (("walk-1", 266, "the top of the street: the first fight comes up at whoever stands here"),
                         ("low", 308, "where the first of them come up from"),
                         ("walk-2", 331, "above the lower casks"),
                         ("mid", 375, "where the second of them come up from"),
                         ("hanne-comes", 372, "where Hanne and hers get up behind the party"),
                         ("walk-3", 385, "below the fourth lamp"),
                         ("walk-4", 407, "above the third lamp"),
                         ("doors", 446, "where the ones with the house doors come up from")):
    _mark(_name, (X, walk(_z), _z), "south", _note)
_mark("cooper-window", (132, 76, 375), "west", "the cooper's upper floor, open to the street", "cooper")
_mark("netloft-window", (114, 76, 420), "east", "the net loft's upper floor, open to the street", "netloft")
_mark("weaver-window", (129, 86, 317), "west", "the weaver's upper floor, open to the street", "weaver")
_mark("eaves", (114, 78, 353), "east", "the smithy's broken upper floor, beside the fifth lamp", "smithy")
for _name, _cell, _note, _place in (
        ("nave", (168, 84, 229), "among the pews", "cathedral"),
        ("tower-foot", (158, 84, 233), "the foot of the bell tower: where they come up behind", "cathedral"),
        ("bell-top", (153, 105, 238), "the bell's own rope, up beside the key", "cathedral"),
        ("bridge", (246, 164, 52), "the castle's bridge", "castle"),
        ("gate-mat", (247, 164, 60), "before the castle gate: a place to set a dish down", "castle"),
        ("castle-gate", (246, 164, 80), "inside the castle gate", "castle"),
        ("wall-walk", (238, 179, 131), "on the castle's south wall", "castle"),
        ("tower-top", (187, 179, 129), "by the mast on the south-west tower", "castle"),
        ("yard-back", (240, 164, 100), "the castle yard, on the way out", "castle"),
        ("board-note", (113, 65, 460), "the note pinned to the quay's board", "quay"),
        ("shore-west", (100, 64, 470), "the harbour's west side, dry in both tides", "quay")):
    _mark(_name, _cell, "south", _note, _place)
