"""denoise.py <drawn frame> <quick frame> <out.png>: take the grain out of a night or lamplit frame.

Runs Open Image Denoise's `oidnDenoise` (its path in $OIDN, else on the PATH) on the drawn frame, before the grade.
The quick frame of the same camera, at the same size, is its guide: it has every texture and edge and no grain.
Nothing of the guide's own colour or light enters the picture. Needs numpy and Pillow."""
import os
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image


def read(path):
    return np.asarray(Image.open(path).convert("RGB")).astype(np.float32) / 255


def pfm(path, x):
    with open(path, "wb") as f:
        f.write(b"PF\n%d %d\n-1.0\n" % (x.shape[1], x.shape[0]) + x[::-1].astype("<f4").tobytes())


if __name__ == "__main__":
    frame, guide = read(sys.argv[1]), read(sys.argv[2])
    if frame.shape != guide.shape:
        sys.exit(f"the guide is {guide.shape[1]}x{guide.shape[0]}, the frame {frame.shape[1]}x{frame.shape[0]}")
    with tempfile.TemporaryDirectory() as d:
        i, a, o = (os.path.join(d, n) for n in ("frame.pfm", "guide.pfm", "out.pfm"))
        pfm(i, frame)
        pfm(a, guide**0.8)
        subprocess.run([os.environ.get("OIDN", "oidnDenoise"), "--ldr", i, "--srgb", "--alb", a, "-o", o, "--quality", "high"], check=True, stdout=subprocess.DEVNULL)
        with open(o, "rb") as f:
            x = np.frombuffer(f.read()[-frame.size * 4 :], "<f4").reshape(frame.shape)[::-1]
    Image.fromarray((x.clip(0, 1) * 255 + 0.5).astype(np.uint8)).save(sys.argv[3])
