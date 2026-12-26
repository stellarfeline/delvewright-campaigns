"""Where every device and every fight stands, in world cells. One table, read by
the pieces (which carry the marks), the rigs (which carry the paths) and the
quests (which fire them)."""

X = 122  # the street's middle column


def walk(z):
    """The street's walk plane at row `z`, down its middle."""
    if z >= 456:
        return 64
    if z == 455:
        return 65
    # each flight drops one at two neighbouring rows, three and four below its foot
    for i in range(9, 0, -1):
        top = STREETS[i][0]
        if z >= top - 3:
            return STREETS[i][1]
        if z == top - 4:
            return STREETS[i][1] + 1
    return 82


# street: (first row of its piece, walk plane)
STREETS = {9: (437, 66), 8: (415, 68), 7: (393, 70), 6: (371, 72), 5: (349, 74),
           4: (327, 76), 3: (305, 78), 2: (283, 80), 1: (261, 82)}


def place_at(z):
    if z >= 459:
        return "quay"
    for i in range(9, 0, -1):
        top = STREETS[i][0]
        if z >= top:
            return f"street-{i}"
        if z >= top - 6:
            return f"flight-{i}"
    raise ValueError(z)


# lamp: centre column and row, half box, the winch the rope is tied to.
LAMPS = {
    1: {"at": (133, 467), "half": (4, 3, 4), "winch": (133, 461)},
    2: {"at": (120, 467), "half": (4, 3, 4), "winch": (114, 466)},
    3: {"at": (X, 424), "half": (4, 3, 4), "winch": (119, 429)},
    4: {"at": (X, 379), "half": (4, 3, 4), "winch": (119, 384)},
    5: {"at": (X, 357), "half": (4, 3, 4), "winch": (119, 351)},
}

# cask: where it lies, the lane it rolls down, the wedge that holds it, the row
# it breaks at, and the cask that must go first.
CASKS = {
    1: {"at": (119, 339), "lane": 121, "wedge": (119, 341), "end": 373, "after": None},
    2: {"at": (125, 339), "lane": 123, "wedge": (125, 341), "end": 373, "after": None},
    3: {"at": (119, 335), "lane": 122, "wedge": (119, 337), "end": 373, "after": 1},
    4: {"at": (119, 272), "lane": 121, "wedge": (119, 274), "end": 306, "after": None},
    5: {"at": (125, 272), "lane": 123, "wedge": (125, 274), "end": 306, "after": None},
    6: {"at": (119, 268), "lane": 122, "wedge": (119, 270), "end": 306, "after": 4},
}
HIT_EVERY = 3  # rows between two blows of a rolling cask


def roll(cask):
    """The rolling cask, tick by tick: `[(x, y, z)]` of its axis' middle."""
    c = CASKS[cask]
    x0, z0 = c["at"][0] + 0.5, c["at"][1] + 0.5
    x1 = c["lane"] + 0.5
    out, z, v, y, vy = [], z0, 0.08, walk(int(z0)) + RADIUS, 0.0
    while z < c["end"] + 0.5:
        out.append((x0 + (x1 - x0) * min(1.0, (z - z0) / 3.0), y, z))
        v = min(0.72, v + 0.045)
        z += v
        floor = walk(int(z)) + RADIUS
        vy -= 0.08
        y += vy
        if y <= floor:
            y, vy = floor, (-0.3 * vy if vy < -0.2 else 0.0)
    return out


RADIUS = 0.75


def hits(cask):
    """`[(tick, x, y, z)]`: the cell the cask is in at each blow it deals."""
    path, out, last = roll(cask), [], None
    z0 = CASKS[cask]["at"][1]
    for t, (x, y, z) in enumerate(path):
        row = int(z)
        if (row - z0) % HIT_EVERY == 0 and row > z0 and row != last:
            last = row
            out.append((t, CASKS[cask]["lane"], walk(row), row))
    return out


# fights: the mark each one is set down at, and what it is.
FIGHTS = {
    "mud-1": (133, 64, 473, "the pits the first two climb out of"),
    "mud-2": (120, 64, 474, "the pits the next four climb out of"),
    "wall": (X, 68, 421, "the row of door-shields across the street"),
    "wall-behind": (X, 68, 418, "the ones behind the shields"),
    "fishmonger-window": (114, 74, 400, "the fishmonger's upper window"),
    "tannery-window": (131, 74, 400, "the tannery's upper window"),
    "pack": (X, 72, 374, "the pack that runs down on the lamp"),
    "eaves-1": (116, 80, 353, "the smithy's eaves"),
    "eaves-2": (116, 80, 356, "the smithy's eaves"),
    "eaves-3": (127, 80, 354, "the goat pen's broken frame"),
    "rush-1": (X, 72, 380, "the foot of the first roll, where they come up from"),
    "rush-2": (X, 78, 307, "the foot of the second roll, where they come up from"),
    "rush-2-shields": (X, 78, 303, "the shields at the head of the last rush"),
    "weaver-window": (130, 82, 312, "the weaver's upper window"),
    "cottage-window": (114, 84, 290, "the cottages' upper window"),
}
START = (140, 64, 465)
FIRE = (138, 64, 464)
CHOOSE = (138, 64, 462)
TOP_FIRE = (X, 82, 265)
TOP_CHOOSE = (120, 82, 264)
# lines across the street: crossing one starts what is ahead.
LINES = [
    ("line-quay-foot", 459, "the foot of the street"),
    ("line-wall", 446, "in sight of the shields"),
    ("line-windows", 410, "below the two windows"),
    ("line-pack", 392, "below the fourth lamp"),
    ("line-eaves", 357, "under the smithy's eaves"),
    ("line-stack", 334, "past the first casks"),
    ("line-upper", 320, "below the weaver's"),
    ("line-top", 270, "past the last casks"),
]
