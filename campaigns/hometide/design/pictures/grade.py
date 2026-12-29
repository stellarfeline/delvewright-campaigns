"""grade.py <drawn frame> <out> [name]: the grade of one picture of design/cameras.json, by its name in grades.json.

Whole-frame grading and nothing local; the same frame gives the same bytes. Needs numpy and Pillow.
ev: exposure in stops, on linear light, highlights rolled off; warm: red up and blue down; split: warm lights, cool darks;
con: an S-curve about middle grey; sat: saturation about the luma. A .jpg is written 2560 wide for the pages."""
import json
import os
import sys

import numpy as np
from PIL import Image

LUMA = np.array([0.2126, 0.7152, 0.0722], np.float32)


def grade(im, ev=0.5, warm=0.1, split=0.08, con=0.15, sat=1.05):
    x = (np.asarray(im.convert("RGB"), np.float32) / 255) ** 2.2 * 2**ev
    x *= np.array([1 + warm, 1 + 0.15 * warm, 1 - warm], np.float32)
    k = 0.6
    x = np.where(x > k, k + (1 - k) * (1 - np.exp(-(x - k) / (1 - k))), x)
    y = np.clip(x, 0, 1) ** (1 / 2.2)
    luma = (y @ LUMA)[..., None]
    y = y + split * (luma - 0.5) * np.array([1, 0.25, -1], np.float32) * 2 * luma * (1 - luma) * 2
    y = np.clip(y, 0, 1)
    y = y + (y * y * (3 - 2 * y) - y) * con
    luma = (y @ LUMA)[..., None]
    y = luma + (y - luma) * sat
    return Image.fromarray((np.clip(y, 0, 1) * 255 + 0.5).astype(np.uint8))


if __name__ == "__main__":
    src, out = sys.argv[1], sys.argv[2]
    name = sys.argv[3] if len(sys.argv) > 3 else os.path.splitext(os.path.basename(src))[0]
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "grades.json")) as f:
        im = grade(Image.open(src), **json.load(f)[name])
    if out.endswith(".jpg"):
        im = im.resize((2560, round(im.height * 2560 / im.width)), Image.LANCZOS)
        im.save(out, quality=88, optimize=True, progressive=True)
    else:
        im.save(out)
