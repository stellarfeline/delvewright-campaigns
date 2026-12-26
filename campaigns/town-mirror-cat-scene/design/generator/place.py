"""Where things stand, in the festival world's own cells. One table, read by the
piece, the rigs and the documents.

The square is the town's own: every cell of it is the festival's, cut out of its
written world. The table runs west to east down the middle of it, its head
under the cathedral's front. `+x` is east, towards the Guest.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CAMPAIGN = os.path.normpath(os.path.join(HERE, "..", ".."))
ROOT = os.path.normpath(os.path.join(CAMPAIGN, "..", ".."))
PREFABS = os.path.join(ROOT, "prefabs")
NAME = "town-mirror-cat-scene"
DSL = "0.94.0"

ORG = (84, 68, 196)      # the piece's low corner
SIZE = (122, 64, 80)
WALK = 84                # the square's walk plane
TOP = 85                 # the table's top, where the cat walks
MID = 240                # the table's middle row
TABLE = (114, 131, 239, 241)   # x0, x1, z0, z1
TRENCH = (116, 119)      # the party's cells, in the table's middle row, floor at 83.5
BASE = (120, TOP, MID)   # the mark every loose body is placed from: its cell's centre
GUEST = (138, WALK, MID)
NORTH, SOUTH = 237, 243
SEATS = [(x, NORTH) for x in (115, 123, 127)] + [(x, SOUTH) for x in (115, 119, 123, 127, 131)]
DISHES = {"chicken": 121, "turnips": 125, "cakes": 129}   # the column each dish stands in
LAMPS = [(x, 90, MID) for x in (113, 118, 123, 128)]
ROOM = (110, 72, 246, 118, 76, 252)   # the room under the square the party starts in
DARK = (100, 74, 214)    # the middle of the black box: a shot in here is a black screen

# name: (cell, facing, note)
MARKS = {
    "start": ((114, 73, 250), "north", "where the party stands before the scene"),
    "bell": ((114, 74, 247), "south", "the bell that starts the scene"),
    "base": (BASE, "east", "the middle of the table's top"),
    "trench": ((TRENCH[1], WALK, MID), "east", "the first of the four places in the table"),
    "guest": (GUEST, "west", "where the Guest sits, at the head of the table"),
    "paw": ((GUEST[0], WALK, MID), "west", "where the paw comes down"),
    "platter": ((118, TOP, MID), "west", "where the platter stands: over the party's places"),
    "bones": ((121, WALK, 250), "east", "where the bones lie across the square"),
    "cat-sits": ((TRENCH[1], TOP, MID + 1), "north", "where the cat sits down beside the party"),
    "chair": ((114, WALK, 238), "south", "the chair the cat takes at breakfast"),
    "dark": (DARK, "east", "inside the black box"),
    "beside": ((112, WALK, 240), "east", "where the party stands for the breakfast"),
    "breakfast": ((114, TOP, MID), "west", "the edge of the table before the party"),
}
for _i, _x in enumerate(range(TRENCH[0], TRENCH[1] + 1)):
    MARKS[f"held-{_i + 1}"] = ((_x, WALK, MID), "east", "a panel that holds one of the party still")
for _n, _x in DISHES.items():
    MARKS[_n] = ((_x, TOP, MID), "south", f"the {_n} on the table")
for _i, _c in enumerate(LAMPS):
    MARKS[f"lamp-{_i + 1}"] = (_c, "south", "a paper lamp over the table")


def base_offset(x, y, z):
    """A point of the world, from the centre of the base mark's cell."""
    return (x - BASE[0] - 0.5, y - BASE[1], z - BASE[2] - 0.5)
