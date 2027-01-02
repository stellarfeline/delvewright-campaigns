"""rules.py: what the server alone decides, asked tick by tick with the world's clock held: the safe ticks of every roll, a hit in each tick of a blow, stamina, the
late roll that still counts, one hit a swing, the dummy's number, the flask."""
import json
import subprocess

from drive import *

R = Console()
run = lambda f: R("execute as %s at @s run function %s:fight/%s" % (WHO, NS, f))


def step(n=1):
    for _ in range(n):
        t = int(re.findall(r"\d+", R("time query gametime"))[-1])
        R("tick step 1")
        while int(re.findall(r"\d+", R("time query gametime"))[-1]) < t + 1:
            time.sleep(0.004)
        time.sleep(0.01)


def calm():
    R.rest()
    R.put("cs_pend", 0)
    R("tag %s remove cs_swept" % WHO)
    R("effect give %s instant_health 1 3 true" % WHO)


g = lambda k: R.sc("cs_" + k)
R("scoreboard players set #still cs 1")
R.choose(blow=0, weight=0, key=0, style=0, far=0)
R("tp %s 91.5 64 72 0 0" % WHO)
time.sleep(0.5)
R("tick freeze")
time.sleep(0.2)
for name in ("roll_thrown_heavy", "roll_thrown_light", "step_back_thrown_heavy", "step_back_thrown_light", "roll_burst_heavy", "roll_burst_light"):
    safe = []
    for t in range(1, 11):
        calm()
        run("start/" + name)
        step(t)
        d = g("dodged")
        run("struck/sweep")
        if g("dodged") > d:
            safe.append(t)
        step(1)
    print("%-24s nothing touches you in its ticks %s" % (name, safe))
cut, through = [], []
for t in range(0, 12):
    calm()
    n = R.sc("cs", "#cut_off")
    run("start/blow_first_a_heavy")
    step(t)
    went = R.sc("cs", "#landed")
    run("struck/sweep")
    kind = g("kind")
    (cut if R.sc("cs", "#cut_off") > n and kind == 3 else through).append(t)
    step(1)
print("blow A heavy, falls in tick 6: a hit ends it before it falls in its ticks %s; after it has fallen in %s" % (cut, through))
# a stagger: how long, and the steadiness after it
calm()
run("struck/sweep")
n = 0
while g("act"):
    step()
    n += 1
print("a sweep's stagger is %d ticks, %d steady ticks after it" % (n - 1, g("steady")))
run("click")
print("  and the next click acts again:", g("kind") == 1)
# stamina
calm()
out = []
while True:
    R("scoreboard players set %s cs_act 0" % WHO), R.put("cs_open_b", 1), R.put("cs_chain", 0)
    before = g("stam")
    run("click")
    out.append((before, g("stam"), g("act") > 0))
    if before == 0 or len(out) > 9:
        break
print("stamina, before and after each click, and whether a blow began:", out)
run("free")
trace = []
for i in range(56):
    step()
    trace.append(g("stam"))
print("  back from nothing: first rise in tick %d, whole in tick %d" % (next(i for i, v in enumerate(trace, 1) if v > 0), next((i for i, v in enumerate(trace, 1) if v >= 100), -1)))
# the late roll
for late in (0, 1):
    got = []
    for d in range(0, 7):
        calm()
        R.choose(far=late)
        w, k = g("wounds"), g("dodged")
        run("struck/sweep")
        step(d) if d else None
        run("start/roll_thrown_heavy") if g("act") == 0 else None
        step(6)
        got.append("dodged" if g("dodged") > k and g("wounds") == w else "hit")
        step(20)
    print("kinder %s: a roll that reaches the server 0 to 6 ticks after the blow: %s" % (("off", "on")[late], got))
R.choose(far=0)
R("tick unfreeze")
calm()
time.sleep(1)
# the flask
run("sips_full")
R("scoreboard players set #still cs 0")
print("tick time:", R("tick query"))
