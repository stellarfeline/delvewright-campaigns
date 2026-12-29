"""The pictures this town puts in the place of the game's: the house doors some carry by night, a light, a cat's wet prints, and what `sea.py` paints.
No picture of the game's is read or copied; only the layout of its 64x64 sheets is the game's."""
import math, os, struct, zlib
import sea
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


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c) + (255,)


def weed(x, y):
    """The swimmers' second layer: weed over the clothes, none before the face."""
    box = next((b for b in ((0, 0, 8, 8, 8), (16, 16, 8, 12, 4), (40, 16, 4, 12, 4), (0, 16, 4, 12, 4), (32, 48, 4, 12, 4), (16, 48, 4, 12, 4))
                if 0 <= x - b[0] < 2 * (b[2] + b[4]) and b[4] <= y - b[1] < b[4] + b[3]), None)
    if box and not (8 <= x < 16 and 8 <= y < 16) and smooth(904, x, y / 5, 1.4) > 0.72:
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


PICTURES = {**sea.PICTURES, "night-weed": "entity/zombie/drowned_outer_layer", "house-door": "entity/shield_base_nopattern",
            "light": "block/magenta_stained_glass", "print": "block/lime_stained_glass"}  # two glasses that stand nowhere in the town
TEXTURES = [{"id": k, "replaces": "minecraft:" + v, "license": {
    "source": "original", "spdx": "original", "note": "Original picture painted by design/generator/hides.py or sea.py, from this project's own skins where it shows a person."}}
    for k, v in PICTURES.items()]


def write():
    png("night-weed", 64, 64, weed)
    png("house-door", 64, 64, door)
    png("light", 128, 128, light)
    png("print", 64, 64, print_)
