"""keys.py: each of the three keys for the roll, with the real client's keys: rolls begun and blocks covered out of ten presses; and how far the third kind of roll carries."""
import math

from drive import *

R, H, W = Console(), Hands(), Wire()
R("scoreboard players set #still cs 1")
at = lambda: [float(v) for v in re.findall(r"(-?[\d.]+)d", R("data get entity %s Pos" % WHO))]


def press(k):
    if k == 0:
        H.down("d", "space"), time.sleep(0.08), H.up("space", "d")
    elif k == 1:
        H.down("d"), time.sleep(0.05), H.down("Shift_L"), time.sleep(0.08), H.up("Shift_L", "d")
    else:
        H.tap("d", 0.05), time.sleep(0.07), H.tap("d", 0.05)


for style in (0, 2):
    for weight in (0, 1):
        for k, name in enumerate(("jump key", "sneak + direction", "double tap")):
            R.choose(blow=0, weight=weight, key=k, style=style, far=0)
            n, far = R.sc("cs_rolls"), []
            for _ in range(10):
                R.rest()
                R("tp %s 91.5 64 76 0 0" % WHO)
                time.sleep(0.35)
                a = at()
                press(k)
                time.sleep(0.8)
                b = at()
                far.append(math.dist(a, b))
            print("%s, %s, %s: %d of 10 presses rolled, %.2f to %.2f blocks" % (("thrown", "burst", "leap")[style], ("heavy", "light")[weight], name, R.sc("cs_rolls") - n, min(far), max(far)))
R.choose(blow=0, weight=0, key=1, style=0)
n = R.sc("cs_rolls")
R("tp %s 91.5 64 76 0 0" % WHO)
for k in ("w", "a", "s", "d"):
    H.tap(k, 0.3), time.sleep(0.05)
H.tap("space"), time.sleep(0.6)
print("walking about and jumping, with sneak as the key: %d rolls" % (R.sc("cs_rolls") - n))
R.choose(key=2)
n = R.sc("cs_rolls")
for k in ("w", "a", "s", "d", "w"):
    H.tap(k, 0.3), time.sleep(0.05)
print("walking about, with the double tap as the key: %d rolls" % (R.sc("cs_rolls") - n))
R.choose(key=0)
H.down("space"), time.sleep(2), H.up("space")
R("scoreboard players set #still cs 0")
