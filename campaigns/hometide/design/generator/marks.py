"""The stations: every cell the story's packages stand something on or send a body to.

One table, in world cells. A station belongs to one place of the site; `pieces.py` writes it into that place's piece and
`site_plan.py` into the graph. The y of a cell is the one a body's feet are in. Streets run north to south, downhill to
the sea; `+x` is east."""

# place: {station: (cell, facing, what it is)}
MARKS = {
    "square": {
        # The long table runs west to east, x 114..131, z 239..241, its top at y 85; the party lies in x 116..119.
        "node-square": ((112, 84, 249), "east", "the square's open south-west corner: where a party gathers"),
        "table": ((118, 85, 240), "east", "the top of the long table over the party's four places"),
        "table-head": ((133, 84, 240), "west", "the head of the table, under the cathedral's front"),
        "table-lamp": ((120, 91, 240), "south", "where the lamp over the long table hangs"),
        "table-winch": ((117, 84, 246), "north", "the winch of that lamp, on the post south of the table"),
        "table-cord": ((120, 86, 240), "west", "the end of its cord: what a party tied on the table can reach"),
        "maren-seat": ((112, 84, 238), "east", "Maren's place at the foot of the table, by day and all night"),
        "fire-square": ((110, 84, 245), "south", "the night's first fire"),
        "list-square": ((110, 84, 248), "north", "the guest list beside it"),
        "rack-1": ((126, 84, 249), "north", "the weapon rack: the lamplighter's spear"),
        "rack-2": ((127, 84, 249), "north", "the weapon rack: the ferryman's great axe"),
        "rack-3": ((128, 84, 249), "north", "the weapon rack: the cook's cleaver and shield"),
        "rack-4": ((129, 84, 249), "north", "the weapon rack: the piper's crossbow"),
    },
    "cathedral": {
        "bell-rope": ((153, 84, 238), "west", "the foot of the bell tower, where the ropes come down"),
        "tower-key": ((151, 105, 239), "west", "beside the bells, at the top of the tower's stair"),
    },
    "street-1": {}, "street-4": {}, "street-5": {}, "street-6": {}, "street-7": {}, "street-8": {},
    "quay": {
        "quay-board": ((113, 64, 460), "south", "the notice board: whose sail it is, and who has the key"),
        "chair-1": ((105, 64, 460), "south", "the first of four chairs against the quay's wall, facing the harbour"),
        "chair-2": ((106, 64, 460), "south", "the second chair"),
        "chair-3": ((107, 64, 460), "south", "the third chair"),
        "chair-4": ((108, 64, 460), "south", "the fourth chair"),
        "fire-quay": ((128, 64, 461), "south", "the night's last fire"),
        "list-quay": ((130, 64, 461), "south", "the guest list beside it"),
    },
    # The harbour of the story is the cove before the quay. By day it is full to y 62.
    "bay": {
        "boat": ((110, 63, 480), "west", "the deck of the party's boat, at the end of its jetty"),
        "boat-aground": ((110, 59, 480), "west", "the same deck when the tide is out"),
        "lock": ((117, 56, 481), "north", "the lock on the harbour floor, on the chain beside the boat"),
        "guest-stand": ((124, 55, 490), "north", "where the Guest of Honour stands and waits"),
        "harbour-floor": ((120, 58, 476), "south", "the harbour floor at the foot of the slip"),
    },
    "castle": {
        "sail": ((185, 179, 129), "north", "the foot of the mast on the south-west tower, where the sail is made fast"),
        "fire-castle": ((196, 164, 112), "west", "a fire in the castle yard"),
        "list-castle": ((196, 164, 115), "west", "the guest list beside it"),
        "cat-blanket": ((206, 164, 116), "north", "where the red blanket is spread in the yard"),
        "cat-slab": ((207, 164, 116), "west", "the bare slab beside it, where she sits"),
        "stop-courtyard": (None, None, "the castle yard before the well"),
    },
    "road-23": {
        "fire-road": ((121, 124, 134), "east", "a fire half way up the castle road"),
        "list-road": ((121, 124, 137), "east", "the guest list beside it"),
    },
    "pond": {
        "cat-spot": (None, None, "where the cat lies"),
        "cat-sheet": ((186, 74, 372), "west", "the bedsheet on its line, between her and the sun"),
        "cat-fish-1": ((177, 74, 374), "north", "the first of three dishes that are not fish"),
        "cat-fish-2": ((178, 74, 374), "north", "the second"),
        "cat-fish-3": ((179, 74, 374), "north", "the third"),
        "cat-dish-night": ((185, 74, 375), "west", "the dish she pushes away at night"),
    },
    # Sets, out past the shoals where nobody rows: laid when the town falls, and seen only in the endings.
    "shoals": {
        "later-stand": ((212, 64, 609), "south", "a year later: where the party stands on the quay"),
        "later-guest": ((212, 64, 612), "north", "a year later: the first of the new guests, just off the boat"),
        "later-boat": ((212, 64, 617), "north", "a year later: the deck of the boat they came in"),
        "later-grindstone": ((206, 64, 600), "south", "a year later: the grindstone in the yard"),
        "later-yard": ((208, 64, 601), "west", "a year later: where the new guest stands to sharpen"),
        "dawn-boat": ((110, 63, 634), "east", "dawn, open sea: the deck of the party's boat"),
        "dawn-other": ((126, 63, 626), "west", "dawn, open sea: the deck of the boat coming the other way"),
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
LAMPS = {1: ((133, 467), (133, 461)), 2: ((120, 467), (114, 466)), 3: ((X, 424), (119, 429)),
         4: ((X, 379), (119, 384)), 5: ((X, 357), (119, 351))}
HOOK = 7
# The casks: where each stands wedged at the top of its run. The wedge is two rows downhill.
CASKS = {1: (119, 339), 2: (125, 339), 3: (119, 335), 4: (119, 272), 5: (125, 272), 6: (119, 268)}


# Stations whose own blocks are not laid yet stand here until they are: the same names, on ground a body can reach.
MEANWHILE = {"table-winch": (117, 84, 247), "list-square": (110, 84, 243), "rack-4": (125, 84, 249),
             "bell-rope": (143, 84, 246), "tower-key": (181, 84, 229),
             "cask-1": (121, 76, 339), "cask-2": (123, 76, 339), "cask-3": (122, 76, 335),
             "boat": (113, 63, 472), "boat-aground": (113, 63, 471), "lock": (112, 63, 471), "guest-stand": (114, 63, 471),
             "harbour-floor": (114, 63, 472)}
UNLAID = ("shoals",)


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
}, "chandler": {
    "rope-locker": ((114, 72, 380), "north", "the chandler's rope locker"),
}, "lighthouse": {
    "lens": ((199, 100, 483), "east", "the crank that turns the lighthouse's lens"),
}, "street-2": {
    "heave-2": ((125, 80, 286), "north", "the barrels at the foot of the second pull"),
    "shoulder-2": ((126, 80, 286), "north", "beside them: where a shoulder goes under a cask"),
    "rain-barrel": ((118, 80, 294), "east", "a rain barrel, where the bell rope is not"),
}})
MARKS["street-5"]["heave-1"] = (125, 74, 352), "north", "the barrels at the foot of the first pull"
MARKS["street-4"]["wedge-day-1"] = (125, 76, 341), "south", "the wedge that holds the first pull's cask"
MARKS["street-1"]["wedge-day-2"] = (125, 82, 274), "south", "the wedge that holds the second pull's cask"
MARKS["quay"]["oil-can"] = (118, 64, 460), "south", "the lighthouse's oil can"
MARKS["square"].update({
    "mat-1": ((122, 85, 239), "north", "a place on the long table: the chicken's"),
    "mat-2": ((125, 85, 239), "north", "a place on the long table: the stew's"),
    "mat-3": ((128, 85, 239), "north", "a place on the long table: the cakes'"),
})
