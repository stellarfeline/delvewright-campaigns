"""What the townsfolk are by night, painted cell by cell: wet clay, no face; and the house doors some of them carry.
No picture of the game's is read or copied; only the layout of its 64x64 sheets is the game's."""
import math, os, struct, zlib
from cells import h, smooth
from dsl import CAMPAIGN


def png(name, w, hh, px):
    raw = b"".join(b"\0" + b"".join(bytes(px(x, y)) for x in range(w)) for y in range(hh))

    def chunk(k, b):
        return struct.pack(">I", len(b)) + k + b + struct.pack(">I", zlib.crc32(k + b))

    os.makedirs(os.path.join(CAMPAIGN, "textures"), exist_ok=True)
    with open(os.path.join(CAMPAIGN, "textures", name + ".png"), "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, hh, 8, 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


CLEAR = (0, 0, 0, 0)
# the models' boxes on the sheet: (u, v, width, height, depth)
ZOMBIE = [(0, 0, 8, 8, 8), (16, 16, 8, 12, 4), (40, 16, 4, 12, 4), (0, 16, 4, 12, 4)]
# the ones with a name still wear their trade; its clothes are the game's own, drawn over this
VILLAGER = [(0, 0, 8, 10, 8), (24, 0, 2, 4, 2), (16, 20, 8, 12, 6), (0, 38, 8, 20, 6), (44, 22, 4, 12, 4), (0, 22, 4, 12, 4)]
DROWNED = ZOMBIE + [(32, 48, 4, 12, 4), (16, 48, 4, 12, 4)]


def drawn(x, y, model):
    for u, v, w, hh, d in model:
        i, j = x - u, y - v
        if (0 <= j < d and d <= i < d + 2 * w) or (d <= j < d + hh and 0 <= i < 2 * (d + w)):
            return True
    return False


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c) + (255,)


def blank(x, y, model):
    if not drawn(x, y, model):
        return CLEAR
    k = 0.86 + 0.2 * smooth(901, x, y, 5.0) + 0.06 * h(902, x, y)
    c = (176, 172, 160)
    foot = y % 16 if y >= 16 else 0
    if y >= 16 and foot > 10:
        c = (112, 100, 86)  # the mud it stood in
    elif y >= 16 and smooth(903, x, y / 4, 2.0) > 0.66:
        c = (136, 126, 110)  # water running off it
    if 8 <= x < 16 and 8 <= y < 16:  # where a face would be: thumbed smooth, a shade in the middle
        d = abs(x - 11.5) + abs(y - 11.5) * 0.8
        k = 0.80 + 0.045 * d
        c = (190, 186, 174)
    return shade(c, k)


def smile(x, y):
    """The ones with a name kept the smile they had at the table (`faces.peeled`), wider than it was."""
    if y in (15, 16) and 8 <= x < 16:
        edge = x in (8, 15)
        return (30, 30, 28, 255) if edge or (y == 16 and x % 2) else (240, 236, 224, 255) if y == 15 else (206, 200, 186, 255)
    if y == 14 and x in (8, 15):
        return (30, 30, 28, 255)
    return blank(x, y, VILLAGER)


def weed(x, y):
    if 8 <= x < 16 and 8 <= y < 16:
        return CLEAR
    if drawn(x, y, DROWNED) and smooth(904, x, y / 5, 1.4) > 0.72:
        return shade((52, 62, 40), 0.8 + 0.4 * h(905, x, y))
    return CLEAR


def door(x, y):
    # plate faces: 1..12 x 1..22 front, 14..25 x 1..22 back; edges round them; handle at 26..38
    if x < 26 and y < 23:
        u = (x - 1) % 13
        c = (96, 68, 40) if u % 4 else (54, 37, 22)
        if y in (4, 5, 17, 18):
            c = (60, 58, 56) if u % 11 else (110, 108, 100)
        if u in (0, 11) or y in (0, 22):
            c = (70, 48, 28)
        if u == 9 and 10 <= y <= 12:
            c = (150, 124, 60)
        return shade(c, 0.85 + 0.25 * smooth(906, x * 3, y, 4.0))
    if 26 <= x < 42 and y < 12:
        return shade((80, 58, 36), 0.9)
    return CLEAR


def light(x, y, n=128):
    """A light seen from the side, its lens at the foot of the picture: it widens and thins to nothing before any edge."""
    out, off = 1 - (y + 0.5) / n, abs((x + 0.5) / n - 0.5)
    if off > 0.47:
        return CLEAR
    return (255, 244, 214, round(165 * (1 - out) ** 1.1 * (0.45 + 0.55 * math.exp(-3 * out)) * math.exp(-(off / (0.06 + 0.36 * out) * 1.9) ** 2)))


def print_(x, y):
    """Two wet prints of a cat's foot, one before the other: a pad and four toes each. Its way is up the picture."""
    for px, py in ((23, 45), (41, 17)):
        u, v = x - px, y - py
        d = min((u / 6.0) ** 2 + ((v - 3) / 4.6) ** 2, *(((u - a) / 2.3) ** 2 + ((v - b) / 3.0) ** 2 for a, b in ((-7, -3), (-2.6, -7), (2.6, -7), (7, -3))))
        if d < 1:
            return (150, 205, 214, 215) if d > 0.55 else (96, 150, 168, 175)
    return CLEAR


PICTURES = {"blank": "entity/zombie/zombie", "blank-thrower": "entity/zombie/drowned", "blank-named": "entity/zombie_villager/zombie_villager",
            "blank-weed": "entity/zombie/drowned_outer_layer", "house-door": "entity/shield_base_nopattern",
            "light": "block/magenta_stained_glass", "print": "block/lime_stained_glass"}  # two glasses that stand nowhere in the town
TEXTURES = [{"id": k, "replaces": "minecraft:" + v, "license": {
    "source": "original", "spdx": "original", "note": "Original picture painted by design/generator/hides.py."}}
    for k, v in PICTURES.items()]


def write():
    png("blank", 64, 64, lambda x, y: blank(x, y, ZOMBIE))
    png("blank-thrower", 64, 64, lambda x, y: blank(x, y, DROWNED))
    png("blank-named", 64, 64, smile)
    png("blank-weed", 64, 64, weed)
    png("house-door", 64, 64, door)
    png("light", 128, 128, light)
    png("print", 64, 64, print_)
