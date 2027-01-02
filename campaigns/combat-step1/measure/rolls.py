"""rolls.py <door>: how far each roll carries, by direction, kind and weight; whether two throws in quick succession add; whether the jump key still jumps; steps and edges."""
import math
import sys

from drive import *

way = {"25755": 0, "25756": 0.05, "25757": 0.1}[sys.argv[1]]
R, H, W = Console(), Hands(), Wire()
spots = lambda ev: [(x, *map(float, c.split()[:3]), int(c.split()[3])) for x, w, n, c in ev if n in ("pos", "poslook") and w == "up"]
R("scoreboard players set #still cs 1")


def roll(keys, hold=0.1, before=0.0, place="91.5 64 76 0 0", after=1.0):
    R.rest()
    R("tp %s %s" % (WHO, place))
    time.sleep(0.4 + 2 * way)
    W.mark()
    if before:
        H.down(*keys)
        time.sleep(before)
    H.down(*(() if before else keys), "space")
    time.sleep(hold)
    H.up("space", *keys)
    time.sleep(after + 2 * way)
    return W.read()


def length(ev):
    at = spots(ev)
    press = next((t for t, w, n, c in ev if n == "input" and int(c) & 16), None)
    a = [p for p in at if p[0] <= press][-1] if [p for p in at if p[0] <= press] else at[0]
    b = at[-1]
    return b[1] - a[1], b[3] - a[3], max(p[2] for p in at) - a[2], sum(1 for _, w, n, _ in ev if n == "teleport")


DIRS = {"ahead": "w", "back": "s", "left": "a", "right": "d", "ahead left": "wa", "ahead right": "wd", "back left": "sa", "back right": "sd", "none": ""}
for style, name in ((0, "thrown"), (1, "burst"), (2, "leap")):
    for weight, heavy in ((0, "heavy"), (1, "light")):
        R.choose(blow=0, weight=weight, key=0, style=style, far=0)
        row = []
        for d, k in DIRS.items():
            x, z, up, back = length(roll(tuple(k), hold=0.45 if style == 1 else 0.1))
            row.append("%s %.2f at %d%s" % (d, math.hypot(x, z), round(math.degrees(math.atan2(-x, z))), " PULLED BACK %d" % back if back else ""))
        print("%s %s, from standing (blocks, degrees to the right of the look): %s" % (name, heavy, "; ".join(row)))
        x, z, up, back = length(roll(("w",), before=0.5, hold=0.45 if style == 1 else 0.1))
        print("   out of a walk: %.2f; highest %.2f" % (math.hypot(x, z), up))
R.choose(style=0, weight=0)
for pitch in (-60, 0, 60):
    x, z, up, back = length(roll(("w",), place="91.5 64 76 0 %d" % pitch))
    print("looking %d degrees down: %.2f ahead, %.2f up" % (pitch, z, up))
# two throws in quick succession
for gap in (1, 2, 3, 5):
    got = []
    for _ in range(3):
        R.rest()
        R("tp %s 91.5 64 76 0 0" % WHO)
        time.sleep(0.5)
        W.mark()
        R("tick freeze")
        time.sleep(0.15)
        for k in range(2):
            R("scoreboard players set #along cs 500"), R("scoreboard players set #up cs 0")
            R("execute as %s at @s rotated ~ 0 run function %s:fight/throw" % (WHO, NS)), R.put("cs_worn", 3)     # asked from outside the tick, so worn one tick more
            R("tick step %d" % (gap if k == 0 else 3))
            time.sleep(0.05 * gap + 0.1)
        R("tick unfreeze")
        time.sleep(0.5)
        got.append([c.split()[2] for _, w, n, c in W.read() if n == "velocity"])
    print("two throws of 0.5, %d ticks apart: the client is told" % gap, got)
# the jump key, when nothing is left to roll with
R("tp %s 91.5 64 76 0 0" % WHO)
R.rest(), R.put("cs_stam", 0), R.put("cs_idle", -200)
time.sleep(0.4)
W.mark()
for _ in range(3):
    H.tap("space")
    time.sleep(0.4)
at = spots(W.read())
print("jump key with nothing left: highest %.3f over the ground" % (max(p[2] for p in at) - 64 if at else 0))
# steps and edges
for style, name, place, k in [(y, *x) for y in (0, 2) for x in (("up the steps", "109.5 64 74.9 0 0", "w"), ("off the edge", "111.2 67 80.5 -90 0", "w"), ("down the far side", "109.5 67 81.2 0 0", "w"), ("into the post", "83.5 64 80 0 0", "w"),
                                                       ("into the wall of the steps", "106.8 64 80.5 -90 0", "w"))]:
    R.choose(style=style, weight=1)
    ev = roll(tuple(k), place=place, after=1.4)
    at = spots(ev)
    print(("thrown", "burst", "leap")[style], "%-26s from %.2f %.2f %.2f to %.2f %.2f %.2f, pulled back %d times" % (name, *at[0][1:4], *at[-1][1:4], sum(1 for _, w, n, _ in ev if n == "teleport")))
R("scoreboard players set #still cs 0")
