"""run.py <door>: what a double tap forward leaves behind when the second press is held on; what a blow's rest does to a double tap; the sprint key on a standing player."""
import math
import sys

from drive import *

R, H, W = Console(), Hands(), Wire()
R("scoreboard players set #still cs 1")
R.choose(blow=0, weight=0, key=3, style=0, far=0)


def speed(keys, wait):
    """Blocks a second over the last second the keys are held, from the client's own positions."""
    R.rest()
    R("tp %s 91.5 64 62 0 0" % WHO)
    time.sleep(0.5)
    W.mark()
    n = R.sc("cs_rolls")
    H.sh("xdotool " + keys)
    time.sleep(wait + 1)
    runs = "running" if "passed" in R("execute if entity @a[name=%s,predicate=%s:fight/running]" % (WHO, NS)) else "walking"
    at = [(t, *map(float, c.split()[:3])) for t, w, k, c in W.read() if k in ("pos", "poslook") and w == "up"]
    H.sh("xdotool keyup w keyup Control_L")
    at = [a for a in at if a[0] > at[-1][0] - 0.8]
    time.sleep(0.5)
    return round(math.dist(at[0][1:], at[-1][1:]) / (at[-1][0] - at[0][0]), 2), runs, R.sc("cs_rolls") - n


for name, keys in (("walking", "keydown w"), ("the sprint key held", "keydown Control_L sleep 0.1 keydown w"), ("a double tap, held on", "keydown w sleep 0.08 keyup w sleep 0.1 keydown w"),
                   ("the same, then the sprint key", "keydown w sleep 0.08 keyup w sleep 0.1 keydown w sleep 0.7 keydown Control_L")):
    print("%-32s blocks a second, the client's own word for it, rolls: %s" % (name, [speed(keys, 1.2) for _ in range(5)]), flush=True)
for gap in (0.05, 0.2, 0.35, 0.5, 0.7):
    n = []
    for _ in range(10):
        R.rest()
        R("tp %s 91.5 64 84 0 0" % WHO)
        time.sleep(0.4)
        a = R.sc("cs_rolls")
        H.sh("xdotool click 1 sleep %.2f keydown a sleep 0.08 keyup a sleep 0.1 keydown a sleep 0.08 keyup a" % gap)
        time.sleep(1.2)
        n.append(R.sc("cs_rolls") - a)
    print("a double tap begun %d ms after a blow's click: %d of 10 rolled" % (gap * 1000, sum(n)), flush=True)
W.mark()
for _ in range(20):
    H.sh("xdotool keydown Control_L sleep 0.1 click 1 sleep 0.1 keyup Control_L")
    time.sleep(0.9)
state, good = 0, 0
for _, _, k, c in W.read():
    state = int(c) if k == "input" else state
    good += k == "action" and c == "7" and bool(state & 64)
print("the sprint key held by a standing player, and a click: %d of 20 clicks left the client with the key's flag up" % good)
R("scoreboard players set #still cs 0")
