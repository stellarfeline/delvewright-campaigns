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
# the south side is open along the dishes: that is the side they go off, and the camera's
SEATS = [(x, NORTH) for x in (117, 122, 125, 128, 131)] + [(x, SOUTH) for x in (114, 117, 131)]
DISHES = {"chicken": 122, "turnips": 125, "cakes": 128}   # the column each dish stands in
ROPES = (113, 118, 123, 128)
LAMPS = [(x, 91, z) for x in ROPES for z in (237, 243)]
CHAIR = (114, WALK, 238)   # the party's own chair, that the cat takes at breakfast
GLOW = [(x, 87, MID) for x in (115, 120, 125, 130)]   # unseen lights that go with the lamps
ROOM = (110, 72, 246, 118, 76, 252)   # the room under the square the party starts in
DARK = (100, 74, 214)    # the middle of the black box: a shot in here is a black screen

# name: (cell, facing, note)
MARKS = {
    "start": ((114, 73, 250), "north", "where the party stands before the scene"),
    "bell": ((114, 74, 247), "south", "the bell that starts the scene"),
    "base": (BASE, "east", "the middle of the table's top"),
    "trench": ((TRENCH[1], WALK, MID), "east", "the first of the four places in the table"),
    "guest": (GUEST, "west", "where the Guest sits, at the head of the table"),
    "dark": (DARK, "east", "inside the black box"),
    "beside": ((112, WALK, 240), "east", "where the party stands for the breakfast"),
}
for _i, _x in enumerate(range(TRENCH[0], TRENCH[1] + 1)):
    MARKS[f"held-{_i + 1}"] = ((_x, WALK, MID), "east", "a panel that holds one of the party still")
# what is built on the base mark, and how far from it: no marks of their own
STAND = {n: ((x, TOP, MID), "south") for n, x in DISHES.items()}
STAND.update({"guest": (GUEST, "west"), "paw": (GUEST, "west"), "platter": ((118, TOP, MID), "east"),
              "bones": ((121, WALK, 251), "east"), "last-piece": ((114, TOP, MID), "west")})
for _i, _c in enumerate(LAMPS):
    MARKS[f"lamp-{_i + 1}"] = (_c, "south", "a paper lamp over the table")
for _i, _c in enumerate(GLOW):
    MARKS[f"glow-{_i + 1}"] = (_c, "south", "an unseen light that goes with the lamps")


def base_offset(x, y, z):
    """A point of the world, from the centre of the base mark's cell."""
    return (x - BASE[0] - 0.5, y - BASE[1], z - BASE[2] - 0.5)
