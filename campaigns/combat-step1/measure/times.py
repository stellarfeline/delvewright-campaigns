"""times.py <door>: from the click to the blow and from the key to the first movement, as the client has them; at the client's end of the door's delay.

The door's own way adds to what comes down: a packet the door writes down at T is at the client at T plus the delay."""
import statistics
import sys

from drive import *

door, way = sys.argv[1], {"25755": 0, "25756": 0.05, "25757": 0.1}[sys.argv[1]]
R, H, W = Console(), Hands(), Wire()
ms = lambda v: "median %3.0f  least %3.0f  most %3.0f  (%d)" % (*(1000 * f(v) for f in (statistics.median, min, max)), len(v)) if v else "none"
first = lambda ev, what, after, way="down", test=lambda c: True: next((t for t, w, n, c in ev if w == way and n == what and t >= after and test(c)), None)
print("door %s: %d ms each way" % (door, way * 1000))
import random
random.seed(1)
for blow, name in enumerate("ABC"):
    for weight, heavy in enumerate(("heavy", "light")):
        R.choose(blow=blow, weight=weight, key=0, style=0, far=0)
        hits, lag = [], []
        for _ in range(12):
            R.rest()
            R("tp Cam 97.5 64 76.4 0 0")
            time.sleep(0.45 + 2 * way + random.random() * 0.05)
            W.mark()
            H.click(t=0.03)
            time.sleep(0.75 + 2 * way)
            ev = W.read()
            t = first(ev, "action", 0, "up")
            n = [c for _, _, w, c in ev if w == "spawn"]
            shown = [x for x, _, w, c in ev if w == "spawn"]
            if t and len(shown) >= 2:
                hits.append(shown[1] + way - t)
        print("  blow %s %-5s click to the number over the dummy, ms: %s" % (name, heavy, ms(hits)))
for style, name in enumerate(("thrown", "burst", "leap")):
    R.choose(blow=0, weight=0, key=0, style=style)
    for moving in (False, True):
        told, moved, left = [], [], []
        for _ in range(12):
            R.rest()
            R("tp Cam 91.5 64 70 0 0")
            time.sleep(0.45 + 2 * way + random.random() * 0.05)
            W.mark()
            H.down("w")
            if moving:
                time.sleep(0.5)
            H.down("space")
            time.sleep(0.1)
            H.up("space")
            time.sleep(0.5 + 2 * way)
            H.up("w")
            time.sleep(0.3)
            ev = W.read()
            t = first(ev, "input", 0, "up", lambda c: int(c) & 16)
            if not t:
                print("   a key was not seen")
                continue
            v = first(ev, "velocity" if style != 1 else "attributes", t)
            told.append(v + way - t)
            at = [(x, float(c.split()[2])) for x, w, n, c in ev if n in ("pos", "poslook")]
            go = next((b[0] for a, b in zip(at, at[1:]) if b[0] > t and b[1] - a[1] > 0.235), None)
            up = next((x for x, w, n, c in ev if n in ("pos", "poslook") and x > t and float(c.split()[1]) > 64.01), None)
            if up:
                left.append(up - t)
            if go:
                moved.append(go - t)
        print("  roll %-6s %-8s key to the client being told, ms: %s\n                       key to the first longer step, ms: %s" % (name, "walking" if moving else "standing", ms(told), ms(moved)))
        if left and style != 1:
            print("                       key to the feet leaving the ground, ms: %s" % ms(left))
