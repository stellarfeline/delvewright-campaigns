"""stairs.py <door>: rolls up a flight of steps from sixteen distances: how often the server pulls the player back, by kind of roll and weight."""
import sys

sys.argv = ["rolls.py", *sys.argv[1:]]
text = open(__file__.replace("stairs.py", "rolls.py")).read()
exec(text[:text.index("DIRS =")])
for style, name in enumerate(("thrown", "burst", "leap")):
    for weight in (0, 1):
        back, size, high = 0, [], []
        for k in range(16):
            R.choose(style=style, weight=weight, key=0)
            ev = roll(("w",), hold=0.3, place="109.5 64 %.2f 0 0" % (73 + 0.17 * k), after=0.6)
            n = sum(1 for _, _, w, _ in ev if w == "teleport")
            back += n > 0
            at = spots(ev)
            size += [round(a[3] - b[3], 2) for a, b in zip(at, at[1:]) if a[3] - b[3] > 0.05]
            high.append(at[-1][2])
        print("%s, %s: pulled back in %d of 16, by %s; ends at heights %s" % (name, ("heavy", "light")[weight], back, size, sorted(high)))
