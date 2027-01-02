"""taps.py <door> <setting of the roll's key> [tries]: a player's own timings through a door: a double tap (each tap 60-110 ms, 60-140 ms between), sneak with a
direction in three orders (sneak held 40-60 ms in the short one), and what is no roll at all. Every try is asked once; the rolls are counted by the server."""
import random
import sys

from drive import *

door, key, tries = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]) if len(sys.argv) > 3 else 40
R, H, W = Console(), Hands(), Wire()
random.seed(7)
R("scoreboard players set #still cs 1")
R.choose(blow=0, weight=0, key=key, style=0, far=0)
BIT = {"w": 1, "s": 2, "a": 4, "d": 8, "space": 16, "50": 32, "Control_L": 64}     # 50 is the left shift key by its number: asked for by name, one press in four never reached the game
ms = lambda a, b: random.uniform(a, b) / 1000


def keys(*steps):
    """+key, -key and seconds, as one line of one process, so that no step waits for another process."""
    H.sh("xdotool " + " ".join("sleep %.3f" % s if isinstance(s, float) else ("keydown " if s[0] == "+" else "keyup ") + s[1:] for s in steps))


def ask(steps, want=1, after=0.95, tell=None):
    R.rest()
    R("tp %s 91.5 64 84 0 0" % WHO)
    time.sleep(0.45)
    W.mark()
    n = R.sc("cs_rolls")
    keys(*steps)
    time.sleep(after)
    n = R.sc("cs_rolls") - n
    if tell and n != want:
        sent = [(t, int(c)) for t, way, w, c in W.read() if w == "input"]
        ups = [b[0] for a, b in zip([(0, 0)] + sent, sent) if b[1] & BIT[tell] and not a[1] & BIT[tell]]
        return n, "client sent %d press%s%s" % (len(ups), "" if len(ups) == 1 else "es", ", %d ms apart" % round(1000 * (ups[1] - ups[0])) if len(ups) > 1 else "")
    return n, ""


def tally(name, rolls, asked=True):
    n = [r for r, _ in rolls]
    if asked:
        print("%s key %d %-34s asked %3d  rolled %3d  twice %d  | lost: %s" % (door, key, name, len(n), sum(r == 1 for r in n), sum(r > 1 for r in n), "; ".join(w for r, w in rolls if r == 0)), flush=True)
    else:
        print("%s key %d %-34s done %3d  rolled unasked %d" % (door, key, name, len(n), sum(r > 0 for r in n)), flush=True)


def tap(k): return ["+" + k, ms(60, 110), "-" + k, ms(60, 140), "+" + k, ms(60, 110), "-" + k]


if key != 1:
    tally("double tap, standing", [ask(tap(k), tell=k) for k in (random.choice("wasd") for _ in range(tries))])
    tally("double tap, walking another way", [ask(["+" + h, 0.4, *tap(k), 0.1, "-" + h], tell=k) for h, k in (random.choice(("wa", "wd", "aw", "dw", "sa", "ds")) for _ in range(tries // 2))])
    tally("double tap, slow (300-360 apart)", [ask(["+" + k, 0.12, "-" + k, ms(180, 240), "+" + k, 0.1, "-" + k], tell=k) for k in (random.choice("wasd") for _ in range(tries // 2))])
if key in (1, 3):
    third = (tries + 2) // 3
    d = lambda: random.choice("wasd")
    tally("direction, then sneak 40-60 ms", [ask(["+" + k, ms(80, 300), "+50", ms(40, 60), "-50", ms(40, 120), "-" + k], tell="50") for k in (d() for _ in range(tries))])
    tally("direction, then sneak 80-150 ms", [ask(["+" + k, ms(80, 300), "+50", ms(80, 150), "-50", ms(40, 120), "-" + k], tell="50") for k in (d() for _ in range(third))])
    tally("sneak, then direction", [ask(["+50", ms(40, 120), "+" + k, ms(60, 150), "-50", ms(20, 80), "-" + k], tell="50") for k in (d() for _ in range(third))])
# nothing of this asks for a roll
n = tries // 2
tally("one press of one direction", [ask(["+" + k, ms(60, 500), "-" + k], 0) for k in (random.choice("wasd") for _ in range(n))], False)
back = []
for _ in range(n):
    steps = []
    for k in random.choice(("adada", "dadad", "wsws")):
        steps += ["+" + k, ms(120, 350), "-" + k] + ([ms(20, 90)] if random.random() < 0.6 else [])
    back.append(ask(steps, 0))
tally("left and right, and on and back", back, False)
tally("walking on, with corrections", [ask(["+w", ms(200, 500), "+" + a, ms(100, 250), "-" + a, ms(150, 400), "+" + b, ms(100, 250), "-" + b, ms(50, 300), "-w"], 0) for a, b in (random.choice(("ad", "da")) for _ in range(n))], False)
tally("the sprint key, and a jump", [ask(["+w", ms(50, 300), "+Control_L", ms(60, 200), "-Control_L", ms(100, 300), "+space", ms(60, 120), "-space", ms(200, 400), "-w"], 0) for _ in range(n)], False)
if key == 3:
    tally("a long crouch, then walking in it", [ask(["+50", 0.6, "+" + k, ms(100, 400), "-" + k, ms(50, 200), "-50"], 0) for k in (random.choice("wasd") for _ in range(n))], False)
R("scoreboard players set #still cs 0")
