"""Her coat: a big grey tabby in white socks, amber eyes, pink inside the ears. Painted cell by cell over the layout of
the game's 64x32 cat sheet, at twice its size, so that a face five cells wide has room for a round pupil in each eye. Her face
is the same on both sides: what is written of it below is the left half, and `mirrored` lays the right one.
No picture of the game's is read or copied."""
import hides
from cells import h

K = 2
GREY, DARK, PALE, WHITE = (150, 153, 157), (96, 99, 106), (184, 187, 188), (238, 238, 234)
PINK, INNER, AMBER, GOLD, BLACK, MOUTH, SPARK = (226, 138, 146), (222, 156, 160), (214, 142, 34), (255, 206, 72), (18, 18, 22), (120, 98, 102), (250, 250, 246)
TEXTURE = {"id": "kelda", "replaces": "minecraft:entity/cat/british_shorthair", "license": {
    "source": "original", "spdx": "original", "note": "Original 128x64 picture painted by design/generator/catscene/coat.py."}}

# box: (u, v, width, height, depth), in the game's own cells
BOXES = {"head": (0, 0, 5, 4, 5), "muzzle": (0, 24, 3, 2, 2), "ear": (0, 10, 1, 1, 2), "other ear": (6, 10, 1, 1, 2), "body": (20, 0, 4, 16, 6),
         "tail": (0, 15, 1, 8, 1), "tip": (4, 15, 1, 8, 1), "hind": (8, 13, 2, 6, 2), "fore": (40, 0, 2, 10, 2)}


def mirrored(rows):
    return [r + r[::-1] for r in rows]


# Vanilla's cat has her eyes at the very edges of her face and as wide as two of its five cells: so has she.
FACE = mirrored(["gdgdg", "aSkag", "ykkyg", "gyygg", "pgggg", "wpggg", "wwpgg", "ppwww"])
MUZZLE = mirrored(["wwN", "wmw", "wwm", "pww"])
INK = {"g": GREY, "d": DARK, "p": PALE, "w": WHITE, "y": GOLD, "a": AMBER, "k": BLACK, "N": PINK, "S": SPARK, "m": MOUTH}


def faces(box):
    """Each side of a box on the sheet: `(name, x, y, width, height)`."""
    u, v, w, hh, d = (n * K for n in box)
    return [("top", u + d, v, w, d), ("under", u + d + w, v, w, d), ("right", u, v + d, d, hh), ("front", u + d, v + d, w, hh),
            ("left", u + d + w, v + d, d, hh), ("back", u + 2 * d + w, v + d, w, hh)]


def paint(part, side, i, j, w, hh):
    if part == "head" and side == "front":
        return INK[FACE[j][i]]
    if part == "muzzle":
        return INK[MUZZLE[j][i]] if side == "front" else WHITE
    if part in ("ear", "other ear"):
        return DARK if side != "front" else INNER if j else GREY
    if part == "head":
        if side == "top":
            return DARK if i in (1, 4, 5, 8) and j > 1 else GREY
        if side in ("left", "right"):  # stripes from the eye back over the cheek
            return DARK if j in (2, 5) and 1 < i < w - 1 else PALE if j > 5 else GREY
        return PALE if side == "under" else GREY
    if part == "body":
        if side == "front":
            return PALE  # her belly
        return DARK if j % 6 in (3, 4) and (side == "back" or i not in (0, 1)) else GREY
    if part in ("tail", "tip"):
        return DARK if j % 5 in (3, 4) or (part == "tip" and j > 10) else GREY
    sock = 4 if part == "fore" else 3
    if side in ("top", "under"):
        return WHITE if side == "under" else GREY
    return WHITE if j >= hh - sock else DARK if (hh - sock - j) % 5 in (3, 4) else GREY


def pixel(x, y):
    for part, box in BOXES.items():
        for side, x0, y0, w, hh in faces(box):
            if x0 <= x < x0 + w and y0 <= y < y0 + hh:
                c = paint(part, side, x - x0, y - y0, w, hh)
                front = part in ("head", "muzzle") and side == "front"
                if part == "head" and front and FACE[y - y0][x - x0] in "yakS":
                    return tuple(c) + (255,)
                return hides.shade(c, 0.95 + 0.1 * h(971, min(x, 2 * x0 + w - 1 - x) if front else x, y))
    return hides.CLEAR


def write():
    hides.png("kelda", 64 * K, 32 * K, pixel)
