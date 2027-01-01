"""field.py: on the field with the real client's own mouse and keys: every block of the camp, the flask, the post's blows with and without a roll, a second player, a death."""
import math

from drive import *

R, H, W = Console(), Hands(), Wire()
ms, sc = time.sleep, R.sc
R("scoreboard players set #still cs 1")
g = lambda k, who=WHO: R.sc("cs_" + k, who)
hp = lambda who=WHO: float(re.search(r"([\d.]+)f", R("data get entity %s Health" % who))[1])
ROWS = [("blow", 3.6, 5, 3), ("weight", 3.6, 11, 2), ("key", -3.6, 5, 3), ("style", -3.6, 11, 3), ("far", -3.6, 17.2, 2)]
for button, name in ((1, "left"), (3, "right")):
    good = bad = 0
    for group, x, z, n in ROWS:
        for i in [*range(1, n), 0]:
            R.rest()
            R("execute as %s anchored eyes run tp @s %s 64 %s facing %s 64.6 %s" % (WHO, 91.5 + x * 0.35, 58.5 + z + 1.7 * i, 91.5 + x, 58.5 + z + 1.7 * i))
            ms(0.5)
            H.click(button)
            ms(0.4)
            good, bad = good + (g(group) == i), bad + (g(group) != i)
            if g(group) != i:
                print("   ", name, group, i, "reads", g(group))
    print("blocks pressed with the %s button: %d answered, %d did not" % (name, good, bad))
R.choose(blow=0, weight=0, key=0, style=0, far=0)
# the flask
R("tp %s 91.5 64 76 0 0" % WHO)
R("damage %s 14 generic" % WHO)
ms(1)
a = hp()
H.tap("2")
H.sh("xdotool mousedown 3")
ms(2)
H.sh("xdotool mouseup 3")
ms(0.5)
print("flask: health %s to %s, sips left %s" % (a, hp(), g("sips")))
H.sh("xdotool mousedown 3")
ms(0.5)
R("execute as %s at @s run function %s:fight/struck/sweep" % (WHO, NS))
ms(1.4)
H.sh("xdotool mouseup 3")
print("struck while drinking: sips left", g("sips"), "health", hp())
H.tap("1")
# the post, standing and rolling: the roll is pressed by eye of the beam's own clock
for how in ("standing", "rolling away", "rolling in"):
    hits = dodges = swings = 0
    w0, d0 = g("wounds"), g("dodged")
    R("scoreboard players set #pk cs -1"), R("scoreboard players set #pt cs 0")
    for _ in range(14):
        R.rest()
        R("effect give %s instant_health 1 3 true" % WHO)
        R("scoreboard players set #pk cs -1"), R("scoreboard players set #pt cs 20"), R("scoreboard players set #still cs 0")
        R("tp %s 83.5 64 79.2 0 0" % WHO)
        R("scoreboard players set #still cs 0")
        t0 = now()
        pressed = False
        while now() - t0 < 4.5:
            k, t = sc("cs", "#pk"), sc("cs", "#pt")
            if k is not None and k >= 0 and how != "standing" and not pressed:
                moves = {0: 16, 1: 30, 2: 16, 3: 30}.get(k, 16)
                if t >= moves - 1:
                    k = "w" if how == "rolling in" else "s"
                    H.down(k), H.tap("space", 0.05), H.up(k)
                    pressed = True
            if k == -1 and now() - t0 > 1.5:
                break
            ms(0.01)
        R("scoreboard players set #still cs 1")
        swings += 1
    print("the post, %s in its way: %d swings, %d hit, %d rolled through" % (how, swings, g("wounds") - w0, g("dodged") - d0))
# two at once
bot = subprocess.Popen(["docker", "run", "--rm", "-i", "--network", "host", "--entrypoint", "node", "delvewright/bot:local", "-e",
    "const b=require('/app/node_modules/mineflayer').createBot({host:'127.0.0.1',port:25751,username:'Two',version:'1.21.11'});b.on('error',()=>{});b._client.on('error',()=>{});setTimeout(()=>{b.quit();setTimeout(()=>process.exit(0),500)},24000)"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
ms(9)
R("tp Two 91.5 64 73.5 180 0"), R("tp %s 91.5 64 71 0 0" % WHO)
R("gamemode adventure Two")
ms(1.5)
print("the second player: stamina %s, act %s, sword %s" % (g("stam", "Two"), g("act", "Two"), "iron_sword" in R("data get entity Two Inventory[0].id") or R("data get entity Two Inventory[0].id")))
R.rest()
n = R.sc("cs_wounds", "Two")
R("execute as Two at @s run function %s:fight/start/roll_thrown_heavy" % NS)
H.click()
ms(0.1)
print("  Cam strikes while Two rolls: acts", g("act"), g("act", "Two"), "Cam's stamina", g("stam"), "Two's", g("stam", "Two"))
ms(1.2)
at = R("data get entity Two Pos")
R("execute as %s at @s run function %s:fight/struck/sweep" % (WHO, NS)), R("execute as Two at @s run function %s:fight/struck/sweep" % NS)
ms(0.15)
print("  both struck in one tick: kinds", g("kind"), g("kind", "Two"), "health", hp(), hp("Two"))
print("  ticks", re.findall(r"[\d.]+ms", R("tick query")))
bot.wait()
# a death
R("scoreboard players set %s cs_steady 0" % WHO)
R("effect clear %s" % WHO)
for _ in range(5):
    R.rest()
    R("execute as %s at @s run function %s:fight/struck/overhead" % (WHO, NS))
    ms(0.3)
ms(1.5)
H.grab("dead")
H.sh("xdotool mousemove 426 275")
ms(1)
H.click()
ms(3)
print("after a death: health %s, free %s, stamina %s, sips %s" % (hp(), g("act") == 0, g("stam"), g("sips")), R("data get entity %s Pos" % WHO))
H.grab("back")
R("scoreboard players set #still cs 0")
