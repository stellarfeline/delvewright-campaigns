"""The Guest of Honour: it stands in the harbour and waits; struck, it comes ashore; it falls, and the sea comes back to it.

Three bodies, one creature. In the harbour the rig `hometide-angler`, as high as a house, stands, topples, lies and stirs.
Ashore, `wave/guest` is what is fought: a body the game walks, whose own picture is empty, and over it the smaller angler
of `angler.walker()`, made and carried by this module's functions (`content/function/night/guest/`).

`state/guest` says where it is; only effects write it, and the functions read it:
0 nowhere yet · 1 stands and waits · 2 is coming ashore · 3 ashore, fighting · 4 lies in the harbour · 5 gets up.

Scores of `ht_night`, all the functions' own: `coats` left on it (3 to 0), `owed` health it had lost when it went under,
`jaws` (below 0 shut, then open and about to bite), `hold` ticks it is held and `held` by what, `lost` seconds it has had
nobody to go for, `down` seconds it has lain with somebody by."""
import math

import angler
import devices
import endings
import hides
import hull
import tells
from acts import *
from devices import S, box, lay, write
from dsl import *

HEALTH = 300
WORN = {3: 210, 2: 130, 1: 60}  # a coat no lamp burns off comes off by itself at this much of its health
STIRS, HEAVES, RISES = 45, 90, 120  # seconds down, with somebody near
HURTS = {1: 10, 2: 6}  # of the 20 a player has: the bite, and every other blow
BITE, SWEEP, SLAM, WAVE = 1, 2, 3, 4
# blow: (ticks of warning, ticks of rest after it, its sound, that sound's pitch, where it lands: (aside, ahead, radius)).
# Drawn, it is 11 wide and reaches from 3 before its middle to 10 behind: a blow lands where the body goes, and a little beyond.
BLOWS = {BITE: (28, 44, "entity.ravager.roar", 0.5, ((0, 1.5, 2.6), (-2.6, 2.2, 2.4), (2.6, 2.2, 2.4), (-1.3, 4.0, 2.2), (1.3, 4.0, 2.2))),
         SWEEP: (32, 44, "entity.ender_dragon.growl", 1.4, ((-4.4, -1.0, 3.0), (4.4, -1.0, 3.0), (-4.2, -5.5, 3.3), (4.2, -5.5, 3.3), (0, -9.0, 3.3))),
         SLAM: (36, 54, "entity.warden.sonic_charge", 0.7, ((0, 0, 4.5),)), WAVE: (30, 46, "entity.elder_guardian.ambient", 0.6, ())}
RING = [4.9 + 0.9 * k for k in range(12)]  # the ring the slam sends out, two ticks to each: to be jumped
RUNS, WIDE = 22, 1.9  # the wave along a line: how many times it moves on by 1.1 blocks, and how far to its sides it catches
LATELY = 60  # seconds a death still counts towards the whole party having lost to it
STAGGER, FLOORED, FED, DAZED, LIT = 1, 2, 3, 4, 5  # `held`
BODY = "{{body:wave/guest}}"
PARTS = "@e[type=minecraft:block_display,tag=ht_guest,limit=250]"
AIM = "@e[type=minecraft:marker,tag=ht_guest_aim,limit=1]"  # which way it means the blow under way
LINE = "@e[type=minecraft:marker,tag=ht_guest_line,limit=1]"  # runs ahead of the wave and marks its way
AIMED = "rotated as " + AIM
TEXTURE = {"id": "guest-body", "replaces": "minecraft:entity/illager/vindicator", "license": {
    "source": "original", "spdx": "original", "note": "An empty 64x64 picture: the body under the Guest's own parts."}}


def foam(tick, heavy, below=0):
    """The sea working round the boat's hull, along both her sides, `below` blocks under its full height."""
    return (tick, [puff("splash", ("boat", dx, -below, dz), 90 * heavy, (0.6, 0.5, 3.5), 0.3) for dx in (-4, 4) for dz in (-4, 4)]
            + [puff("cloud", ("boat", dx, -below, 0), 14 * heavy, (0.7, 0.3, 6.0), 0.03) for dx in (-4, 4)])


# the water is up over her deck and she strains at the mud; with its last layer she comes free, behind her own spray
BREAKS_FREE = [
    (92, [sound("block.wooden_door.open", "boat", 4.0, 0.5)]), foam(94, 1, 4), foam(102, 1, 3),
    (108, [sound("block.wooden_door.close", "boat", 4.0, 0.5)]), foam(110, 2, 2),
    (116, [sound("block.wooden_door.open", "boat", 5.0, 0.6)]), foam(118, 3, 1),
    *((t, [puff("explosion", ("boat", 0, 0, 0), 14, (3.2, 1.2, 5.5))]) for t in (122, 124, 126, 128)),
    (124, [puff("splash", ("boat", 0, 1, dz), 900, (4.5, 2.5, 4.0), 0.4) for dz in (-4, 4)]
     + [puff("cloud", ("boat", 0, 0, dz), 260, (3.8, 1.2, 4.0), 0.1) for dz in (-4, 4)]
     + [sound("entity.generic.splash", "boat", 6.0, 0.6), sound("entity.player.splash.high_speed", "boat", 6.0, 0.6),
        sound("block.wooden_door.close", "boat", 6.0, 0.5)]),
    (125, [run("boat_afloat")]), foam(127, 5), foam(133, 3), (138, [sound("entity.boat.paddle_water", "boat", 4.0, 0.6)]), foam(142, 1)]


GUEST = {"id": "wave/guest", "anchor": "anchor/guest-shore", "health_bar": {"range": 64, "title": "The Guest of Honour", "color": "blue", "style": "notched_6"},
         "mobs": [{"entity": "minecraft:vindicator", "name": "The Guest of Honour", "count": 1,
                   "attributes": {"attack_damage": 1, "follow_range": 64, "max_health": HEALTH, "movement_speed": 0.33,
                                  "scale": 3.5, "knockback_resistance": 1}}]}
DISHES = {1: "chicken", 2: "stew", 3: "cakes"}  # the lamp each is set down under


def fn(name):
    return "{{own:night/guest/%s}}" % name


def guest(name, *lines):
    write("guest/" + name, *lines)


def score(name, v):
    return "scoreboard players set %s %s %d" % (name, S, v)


def on(name, m):
    return "score %s %s matches %s" % (name, S, m)


STATE = "score {{score:state/guest}} matches %s"
# It lies in the harbour: it has fallen once, and is not up. A play starts from the flags alone, so 0 counts.
LIES = ["if score {{score:flag/guest-felled}} matches 1", "unless score {{score:state/guest}} matches 1..3", "unless score {{score:state/guest}} matches 5"]


# --- its functions --------------------------------------------------------------------------

def nbt(p):
    f = lambda k: "[%s]" % ",".join("%gf" % round(v, 4) for v in p[k])
    return "{translation:%s,left_rotation:%s,scale:%s,right_rotation:[0f,0f,0f,1f]}" % (f("translation"), f("left_rotation"), f("scale"))


def state(block):
    name, _, props = block.partition("[")
    props = ",".join('%s:"%s"' % tuple(kv.split("=")) for kv in props.rstrip("]").split(",")) if props else ""
    return '{Name:"minecraft:%s"%s}' % (name, ",Properties:{%s}" % props if props else "")


def made():
    out = ["# What walks over the body: every part of it, put on by the next step.", "function " + fn("gone")]
    for g, block, shut, wide in angler.walker():
        moves = shut != wide
        out.append("execute positioned {{pos:anchor/guest-shore}} run summon minecraft:block_display ~ ~ ~ {Tags:[\"ht_guest\",\"ht_guest_%s\"%s],teleport_duration:3,"
                   "view_range:4f,%sblock_state:%s,transformation:%s%s}" % (
                       g, ',"ht_guest_mouth"' if moves else "", "brightness:{sky:15,block:15}," if g == "lure" else "", state(block), nbt(shut),
                       ",data:{shut:%s,open:%s}" % (nbt(shut), nbt(wide)) if moves else ""))
    for n in (1, 2, 3):
        out.append("execute unless %s run kill @e[type=minecraft:block_display,tag=ht_guest_coat-%d]" % (on("coats", "%d.." % n), n))
    out += ["execute positioned {{pos:anchor/guest-shore}} run summon minecraft:marker ~ ~ ~ {Tags:[\"ht_guest_sea\",\"ht_guest_%s\"]}" % k for k in ("ring", "wave", "line", "aim")]
    out.append("function " + fn("hull"))
    guest("made", *out)


def heard(name, volume, pitch, category="hostile"):
    return "playsound minecraft:%s %s @a ~ ~ ~ %s %s" % (name, category, volume, pitch)


def here(*a):
    return "execute at @s run " + heard(*a)


def edge(blow):
    """`[(aside, ahead)]`: points round the outside of all a blow reaches, for feet on the ground there."""
    spots = [(a, z, math.sqrt(r * r - 1)) for a, z, r in BLOWS[blow][4]]  # each is a ball about a point one block up
    out = []
    for a, z, r in spots:
        n = round(2 * math.pi * r / 0.6)
        for k in range(n):
            p = (a + r * math.sin(2 * math.pi * k / n), z + r * math.cos(2 * math.pi * k / n))
            if all(math.hypot(p[0] - b, p[1] - c) >= q - 0.01 for b, c, q in spots):
                out.append((round(p[0], 2), round(p[1], 2)))
    return out


def blows():
    """Its blows: which one, the warning, and where it lands. Its body's own blow takes nothing (`mild`)."""
    there = lambda a, z: "rotated ~ 0 positioned ^%g ^1 ^%g" % (a, z)
    who = "@a[distance=..%g,gamemode=adventure]"
    hit = lambda n: "run scoreboard players set @s ht_bitten %d" % n
    free, none = "if block ~ ~%g ~ #minecraft:replaceable", "unless block ~ ~%g ~ #minecraft:replaceable"
    on_ground = lambda then: ["execute positioned ~ ~%d ~ %s %s run return run function %s" % (dy, free % 0.1, none % -0.5, fn(then)) for dy in (0, 1, -1, 2, -2, 3, -3)]
    guest("jaws", "# Two ticks of what it is about to do.", "scoreboard players add sea %s 2" % S,
          "execute if %s if %s run function %s" % (on("hold", "1.."), on("blow", str(BITE)), fn("mouth_shut")),
          "execute if %s run %s" % (on("hold", "1.."), score("brace", 0)), "execute if %s run %s" % (on("hold", "1.."), score("blow", 0)),
          "# What is left of its rest runs on while it is held: a device never brings a blow nearer.",
          "execute if %s unless %s run return run %s" % (on("hold", "1.."), on("jaws", "..-1"), score("jaws", 0)),
          "execute if %s run return run scoreboard players add jaws %s 2" % (on("jaws", "..-1"), S),
          "execute unless %s run function %s" % (on("blow", "1.."), fn("chooses")), "execute unless %s run return 0" % on("blow", "1.."),
          "scoreboard players add jaws %s 2" % S,
          *(row for b, (warning, rest, sound_, pitch, _) in BLOWS.items() for row in (
              "execute if %s if %s run %s" % (on("blow", str(b)), on("jaws", "2"), here(sound_, 1.8, pitch)),
              *("execute if %s if %s run %s" % (on("blow", str(b)), on("jaws", str(t)), score("shows", b)) for t in range(2, warning, 6)),
              "execute if %s if %s %s run return run function %s" % (on("blow", str(b)), on("jaws", "%d.." % warning), AIMED, fn("strikes_%d" % b)))))
    # it means whoever is well within its reach: a step back is time enough
    reached = lambda b: ["execute %s if entity %s run %s" % (there(a, z), who % r, score("in-%d" % b, 1)) for a, z, r in BLOWS[b][4][:3 if b == BITE else None]]
    pick = lambda b, *tests: "execute %s run return run function %s" % (" ".join("if " + t for t in tests), fn("means_%d" % b))
    guest("chooses", "# As the body: who is where, and what for them.", score("in-1", 0), score("in-2", 0), *reached(BITE), *reached(SWEEP),
          pick(SLAM, on("turns", "3.."), "entity " + who % 9), pick(SWEEP, on("in-2", "1"), on("in-1", "0")),
          pick(SWEEP, on("in-2", "1"), "score last %s matches %d" % (S, BITE)), pick(BITE, on("in-1", "1")),
          pick(WAVE, on("sea", "100.."), "entity @a[distance=8..26,gamemode=adventure]"))
    for b in BLOWS:
        guest("means_%d" % b, score("blow", b), score("jaws", 0), "scoreboard players add turns %s 1" % S, *([score("turns", 0)] if b == SLAM else []),
              score("brace", 2 if b == BITE else 1), "# From here on it neither walks nor turns.",
              "execute %srotated ~ 0 run tp %s ~ ~ ~ ~ ~" % ("facing entity @p[distance=8..,gamemode=adventure] feet " if b == WAVE else "", AIM), *(["function " + fn("mouth_open")] if b == BITE else []))
        guest("shows_%d" % b, *(["# The way the wave will run.", score("line", 1), "execute rotated ~ 0 positioned ^ ^ ^4 run tp %s ~ ~ ~ ~ ~" % LINE,
                                 *["execute if %s as %s at @s run function %s" % (on("line", "1"), LINE, fn("line"))] * RUNS] if b == WAVE else [
            "# The edge of the ground it means.", *("execute rotated ~ 0 positioned ^%g ^ ^%g run function %s" % (a, z, fn("mark_at")) for a, z in edge(b))]))
        warning, rest, *_ = BLOWS[b]
        guest("strikes_%d" % b, score("last", b), score("blow", 0), score("jaws", -rest), score("brace", 0), score("after", 7), score("still", 0) if b != WAVE else score("sea", 0),
              *("execute %s as %s %s" % (there(a, z), who % r, hit(1 if b == BITE else 2)) for a, z, r in BLOWS[b][4]),
              *{BITE: ["function " + fn("mouth_shut"), here("entity.evoker_fangs.attack", 1.8, 0.5)],
                SWEEP: [here("entity.player.attack.sweep", 2, 0.5), here("entity.generic.splash", 1.6, 0.7),
                        *("execute %s run particle minecraft:splash ~ ~ ~ %g 0.5 %g 0.3 90 force" % (there(a, z), r / 2, r / 2) for a, z, r in BLOWS[b][4])],
                SLAM: [here("entity.generic.explode", 1.8, 0.6), "particle minecraft:dust_plume ~ ~0.3 ~ 2.6 0.2 2.6 0.05 80 force", "tp @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] ~ ~ ~", score("ring", 1)],
                WAVE: [here("item.trident.riptide_3", 2, 0.6), "execute rotated ~ 0 positioned ^ ^ ^4 run tp @e[type=minecraft:marker,tag=ht_guest_wave,limit=1] ~ ~ ~ ~ ~", score("wave", 1)]}[b])
    guest("mark_at", "# Here, on whatever ground there is.", *on_ground("mark_on"))
    guest("mark_on", "# Something that shines by itself: the ground there is dark.", "particle minecraft:glow_squid_ink ~ ~0.2 ~ 0 0 0 0 1 force")
    # one step of 1.1 blocks over the ground, up or down with it: the wave goes by it, and before it its marks, so what is marked is what it runs over
    goes = lambda wall: ["tp @s ^ ^ ^1.1", "execute at @s %s %s run tp @s ~ ~-1 ~" % (free % 0.2, free % -0.8),
                         "execute at @s %s %s run return run %s" % (none % 0.2, none % 1.2, wall), "execute at @s %s run tp @s ~ ~1 ~" % (none % 0.2)]
    guest("line", "# One step of the wave's way, marked.", *goes(score("line", 0)),
          *("execute at @s positioned ^%g ^ ^%g run function %s" % (s * WIDE * 0.85, a, fn("mark_at")) for s in (-1, 1) for a in (0, 0.55)))
    guest("ring", "# It runs out along the ground, and passes under whoever is in the air.",
          *("execute if %s at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function %s" % (on("ring", str(k + 1)), fn("ring_%d" % k)) for k in range(len(RING))),
          "scoreboard players add ring %s 1" % S, "execute if %s run %s" % (on("ring", "%d.." % (len(RING) + 1)), score("ring", 0)))
    for k, r in enumerate(RING):
        n = round(r * 7)
        guest("ring_%d" % k, *("execute rotated %.1f 0 positioned ^ ^ ^%.2f run function %s" % (360 * a / n, r, fn("ring_at")) for a in range(n)))
    guest("ring_at", "# Here, on whatever ground there is: up steps and down them.",
          *on_ground("ring_on"))
    guest("ring_on", "execute as @a[distance=..0.65,gamemode=adventure] if predicate %s:stands %s" % (NAME, hit(2)), "particle minecraft:splash ~ ~0.2 ~ 0.2 0.1 0.2 0.05 5 force",
          "particle minecraft:dust{color:[0.75,0.95,0.95],scale:1.6} ~ ~0.25 ~ 0.1 0.15 0.1 0 1 force")
    guest("wave", "execute as @e[type=minecraft:marker,tag=ht_guest_wave,limit=1] at @s run function " + fn("runs_on"), "execute if %s run scoreboard players add wave %s 1" % (on("wave", "1.."), S),
          "execute if %s run %s" % (on("wave", "%d.." % (RUNS + 1)), score("wave", 0)))
    guest("breaks_up", "# Against a wall.", score("wave", 0), "particle minecraft:splash ~ ~1 ~ 1.2 1 1.2 0.3 120 force", "execute at @s run playsound minecraft:entity.generic.splash hostile @a ~ ~ ~ 1 0.8")
    guest("runs_on", "# As the wave.", *goes("function " + fn("breaks_up")),
          "execute at @s positioned ~ ~1 ~ as @a[distance=..%g,gamemode=adventure] %s" % (WIDE, hit(2)),
          *("execute at @s positioned ^%g ^0.3 ^ run particle minecraft:%s ~ ~ ~ 0.3 %g 0.3 0.05 %d force" % (a, k, h, n) for a in (-1.4, -0.5, 0.5, 1.4) for k, h, n in (("splash", 0.5, 22), ("cloud", 0.3, 2))),
          "execute at @s run playsound minecraft:entity.player.splash hostile @a ~ ~ ~ 0.7 0.6")


def functions():
    made()
    hull.functions()
    mouth = "execute as @e[type=minecraft:block_display,tag=ht_guest_mouth,limit=100] run data modify entity @s transformation set from entity @s data.%s"
    for name, ticks in (("open", 8), ("shut", 3)):
        guest("mouth_" + name, mouth % name, "execute as @e[type=minecraft:block_display,tag=ht_guest_mouth,limit=100] run "
              "data merge entity @s {start_interpolation:0,interpolation_duration:%d}" % ticks)
    guest("gone", "kill @e[type=minecraft:block_display,tag=ht_guest]", "kill @e[type=minecraft:marker,tag=ht_guest_sea]", "function " + fn("hull_gone"))
    guest("fresh", "# Whole again: every coat on, and nothing of the last fight kept.", "scoreboard objectives add %s dummy" % S,
          score("ashore", 0), score("coats", 3), score("owed", 0), score("down", 0), score("met", 0), score("beaten", 0))
    guest("comes", "# It is ashore: what it looks like, and the clock of the fight.", "scoreboard objectives add %s dummy" % S,
          *(score(n, 0) for n in ("hold", "held", "lost", "jaws", "blow", "shows", "last", "turns", "after", "brace", "rush", "rushes", "sea", "ring", "wave", "gait", "settled", "far", "beam", "still", "at-x", "at-z")), score("mild", 1),
          "execute store result score guests %s if entity @a[gamemode=!spectator]" % S,
          "execute unless %s run function %s" % (on("met", "1"), fn("nobody_lost")),
          "execute if %s run %s" % (on("met", "1"), score("guests", 0)), score("met", 1), score("ashore", 1),
          "# Whoever it comes up beside has as long as after a bite before it begins to mean anything.", score("jaws", -BLOWS[BITE][1]),
          "function " + fn("made"),
          "execute at %s run %s" % (BODY, heard("entity.elder_guardian.curse", 2, 0.6)),
          "schedule function %s 2t" % fn("step"))
    guest("step", "# Two ticks of the fight.", "execute unless %s run return run function %s" % (STATE % "2..3", fn("topples")),
          "schedule function %s 2t" % fn("step"), "scoreboard players set @a ht_bitten 0", "function " + fn("felt"), "function " + fn("tallies"), "execute unless entity %s run return 0" % BODY,
          "scoreboard players add gait %s 1" % S, "scoreboard players add beam %s 2" % S,
          "execute if %s run %s" % (on("beam", "160.."), score("beam", 0)),
          "execute if %s run scoreboard players remove hold %s 2" % (on("hold", "1.."), S),
          "execute unless %s run %s" % (on("hold", "1.."), score("held", 0)),
          "execute if %s run function %s" % (on("ring", "1.."), fn("ring")), "execute if %s run function %s" % (on("wave", "1.."), fn("wave")),
          score("shows", 0), "execute as %s at @s run function %s" % (BODY, fn("walks")),
          "# Its marks, from where it stands and the way it means: `jaws` says when.", "execute if %s at %s run tp %s ~ ~ ~" % (on("shows", "1.."), BODY, AIM),
          *("execute if %s at %s run function %s" % (on("shows", str(b)), AIM, fn("shows_%d" % b)) for b in BLOWS),
          "execute if %s as %s at @s run function %s" % (on("gait", "10.."), BODY, fn("heeds")))
    # who has lost to it: everybody present has died in this fight within the last LATELY, however soon each came back
    guest("nobody_lost", "# A new fight: nobody has died in it.", "scoreboard objectives add ht_died deathCount", "scoreboard objectives add ht_lost dummy", "scoreboard objectives add ht_bitten dummy",
          *hull.OWN,
          "scoreboard players set @a ht_died 0", "scoreboard players reset * ht_lost", score("beaten", 0), score("all-back", 0))
    guest("tallies", "# `ht_lost`: for how long yet a death of this player's in this fight still counts, in steps of the fight.",
          "scoreboard players remove @a[scores={ht_lost=1..}] ht_lost 1", "scoreboard players add @a ht_lost 0",
          "scoreboard players set @a[scores={ht_died=1..}] ht_lost %d" % (LATELY * 10), "scoreboard players set @a ht_died 0",
          "# Whoever still lies there has lost, and the party is not asked before everybody is up: that moment is the wipe's own, if they all lay there at once.",
          "scoreboard players add all-back %s 1" % S,
          'execute as @a[gamemode=!spectator] if data entity @s {Health:0.0f} run scoreboard players set all-back %s 0' % S,
          'execute as @a[gamemode=!spectator] if data entity @s {Health:0.0f} run scoreboard players set @s ht_lost %d' % (LATELY * 10),
          score("beaten", 0),
          "execute if %s if entity %s if entity @a[gamemode=!spectator] run %s" % (on("all-back", "3.."), BODY, score("beaten", 1)),
          "execute as @a[gamemode=!spectator] unless score @s ht_lost matches 1.. run " + score("beaten", 0))
    # how it goes: a waddle on its fins, and what each thing that holds it does to it, by the turn and height of the whole
    put_on = lambda yaw, pitch, up: "rotated ~%s %g positioned ~ ~%g ~ run function %s" % ("%g" % yaw if yaw else "", pitch, up, fn("carried"))
    sway = [(0, -2, 0), (4, -1, 0.25), (6, 1, 0.45), (4, 2, 0.25), (0, 2, 0), (-4, 1, 0.25), (-6, -1, 0.45), (-4, -2, 0.25), (-2, -2, 0.1), (0, -2, 0)]
    blows()
    guest("walks", "# As the body, where it stands.", *("scoreboard players add %s %s 0" % (n, S) for n in ("gait", "held")),
          "function " + fn("jaws"),
          "scoreboard players add mild %s 1" % S, "execute if %s run %s" % (on("mild", "3.."), score("mild", 1)),
          "execute if %s run particle minecraft:falling_water ~ ~5 ~ 2.4 2 2.4 0 8" % on("coats", "3"),
          "execute if %s %s" % (on("held", str(STAGGER)), put_on(0, -24, 0.2)),
          "execute if %s if %s %s" % (on("held", str(FLOORED)), on("hold", "14.."), put_on(0, -76, 2.6)),
          "execute if %s unless %s %s" % (on("held", str(FLOORED)), on("hold", "14.."), put_on(0, -30, 0.6)),
          "execute if %s if %s %s" % (on("held", str(FED)), on("gait", "..5"), put_on(0, 34, 0.4)),
          "execute if %s unless %s %s" % (on("held", str(FED)), on("gait", "..5"), put_on(0, 26, 0.4)),
          "execute if %s %s" % (on("held", str(DAZED)), put_on(0, -14, 0)),
          "execute if %s %s" % (on("held", str(LIT)), put_on(16, 6, 0)),
          "execute unless %s run return 0" % on("held", "0"),
          "execute if %s %s run return run function %s" % (on("blow", "1.."), AIMED, fn("winds_up")),
          "execute if %s %s run return run function %s" % (on("after", "1.."), AIMED, fn("follows")),
          *("execute if %s %s" % (on("gait", str(k + 1)), put_on(*w)) for k, w in enumerate(sway)))
    # the body says which blow is coming, and where it goes
    m = lambda what, a, b, *pose: "execute if %s if %s %s" % (on("blow", str(what)), on("jaws", "%s..%s" % (a, b)), put_on(*pose))
    guest("winds_up", "scoreboard players add jaws %s 0" % S, m(BITE, 0, 8, 0, -8, 0.2), m(BITE, 9, "", 0, -16, 0.5), m(SWEEP, 0, 10, -14, 0, 0), m(SWEEP, 11, "", -38, 2, 0.2),
          m(SLAM, 0, 10, 0, -12, 0.8), m(SLAM, 11, 20, 0, -24, 1.8), m(SLAM, 21, "", 0, -32, 2.8), m(WAVE, 0, 12, 0, 12, 0), m(WAVE, 13, "", 0, 24, 0.4))
    f = lambda what, a, *pose: "execute if %s if %s %s" % (on("last", str(what)), on("after", str(a)), put_on(*pose))
    guest("follows", f(BITE, "3..", 0, 18, 0.1), f(BITE, "1..2", 0, 6, 0), f(SWEEP, "5..", 20, 0, 0.2), f(SWEEP, "3..4", 66, -2, 0.2), f(SWEEP, "2", 30, 0, 0.1), f(SWEEP, "1", 8, 0, 0),
          f(SLAM, "3..", 0, 12, 0), f(SLAM, "1..2", 0, 4, 0), f(WAVE, "3..", 0, -20, 0.6), f(WAVE, "1..2", 0, -8, 0.2), "scoreboard players remove after %s 1" % S)
    guest("heeds", "# Once a second, as the body: has it anybody to go for, and where has it got to?", score("gait", 0),
          "scoreboard players add settled %s 1" % S,
          "execute store result score hp %s run data get entity @s Health" % S,
          *("execute if %s if %s if %s run function %s" % (on("settled", "8.."), on("hp", "..%d" % WORN[n]), on("coats", str(n)), fn("sheds")) for n in (3, 2, 1)),
          "execute if entity @a[distance=..16,gamemode=adventure] run %s" % here("entity.warden.step", 1.6, 0.6),
          "# `near`: how far off the nearest of the party is, squared. Nobody nearer than a second ago, and not in reach: it has lost them.",
          *("execute store result score g%s %s run data get entity @s Pos[%d]" % (a, S, i) for a, i in (("x", 0), ("y", 1), ("z", 2))),
          *("scoreboard players operation at-%s %s -= g%s %s" % (a, S, a, S) for a in "xz"),
          "scoreboard players add still %s 1" % S,
          *("execute unless score at-%s %s matches 0 run %s" % (a, S, score("still", 0)) for a in "xz"),
          *("scoreboard players operation at-%s %s = g%s %s" % (a, S, a, S) for a in "xz"),
          "scoreboard players operation was %s = near %s" % (S, S), score("near", 999999),
          "execute as @p[gamemode=adventure] store result score px %s run data get entity @s Pos[0]" % S,
          "execute as @p[gamemode=adventure] store result score pz %s run data get entity @s Pos[2]" % S,
          *("scoreboard players operation p%s %s -= g%s %s" % (a, S, a, S) for a in "xz"),
          *("scoreboard players operation p%s %s *= p%s %s" % (a, S, a, S) for a in "xz"),
          "execute if entity @p[gamemode=adventure] run scoreboard players operation near %s = px %s" % (S, S),
          "execute if entity @p[gamemode=adventure] run scoreboard players operation near %s += pz %s" % (S, S),
          "# Everybody is far off: now and then it runs.", score("rush", 0), "scoreboard players add rushes %s 1" % S,
          "execute if %s if %s unless %s run function %s" % (on("rushes", "7.."), on("near", "81..2500"), on("hold", "1.."), fn("rushes")),
          "scoreboard players add lost %s 1" % S,
          "execute if score near %s < was %s run %s" % (S, S, score("lost", 0)),
          "execute if entity @a[distance=..8,gamemode=adventure] run %s" % score("lost", 0),
          "execute if %s run %s" % (on("hold", "1.."), score("lost", 0)), "execute if %s unless %s run %s" % (on("hold", "1.."), on("held", str(LIT)), score("still", 0)),
          "# Eight seconds on one spot without a bite: it is after somebody it cannot get to.",
          "execute if %s run %s" % (on("still", "8.."), score("lost", 60)),
          "# Past the harbour's mouth or down off the quay's outer side is the open sea, and it is not fought there.",
          *("execute if %s run %s" % (c, score("lost", 60)) for c in (on("gz", "506.."), "%s if %s" % (on("gz", "464.."), on("gx", "156..")),
                                                                    "%s if %s" % (on("gz", "464.."), on("gx", "..96")), on("gy", "..52"))),
          "execute if %s if %s if score up-oil %s matches 1 unless %s run function %s" % (
              on("gz", "456.."), on("beam", "96..124"), S, on("hold", "1.."), fn("lit")))
    guest("rushes", score("rushes", 0), score("rush", 1), here("entity.ravager.roar", 2, 0.8))
    guest("sheds", "# A coat comes off: burnt, or beaten through.",
          "execute unless %s run return 0" % on("coats", "1.."),
          *("execute if %s run kill @e[type=minecraft:block_display,tag=ht_guest_coat-%d]" % (on("coats", str(n)), n) for n in (1, 2, 3)),
          "scoreboard players remove coats %s 1" % S,
          "particle minecraft:splash ~ ~4 ~ 2.6 2.4 2.6 0.2 300 force", "particle minecraft:cloud ~ ~4 ~ 2.2 2 2.2 0.08 60 force",
          here("entity.generic.extinguish_fire", 2, 0.6), here("entity.elder_guardian.hurt", 2, 0.6),
          *("execute if %s run %s" % (on("coats", str(n)), tells.cue("coat-%d" % n, t)) for n, t in (
              (2, "The sea water runs off it. There is weed underneath."), (1, "The weed is gone. There is stone underneath."),
              (0, "The stone is gone. Now it is only the Guest."))))
    held = lambda what, ticks: [score("held", what), score("hold", ticks), score("lost", 0)]
    guest("burnt", *held(STAGGER, 56), "function " + fn("sheds"))
    guest("floored", "execute if %s run return 0" % on("held", str(FLOORED)), *held(FLOORED, 84), here("entity.warden.attack_impact", 2, 0.5),
          "particle minecraft:dust_plume ~ ~0.5 ~ 2.5 0.3 2.5 0.02 60 force")
    guest("lit", *held(LIT, 40), "particle minecraft:end_rod ~ ~5 ~ 2.5 2.5 2.5 0.02 60 force", here("block.beacon.ambient", 2, 1.6),
          score("glare", 1), "schedule function %s 10t" % fn("glare_ends"))
    guest("glare_ends", score("glare", 0))
    guest("dazed", "execute as %s at @s run function %s" % (BODY, fn("listens")))
    guest("listens", *held(DAZED, 200), tells.cue("dazed", "It thinks dinner is over."))
    inside = lambda mark, x, y, z: "execute positioned {{pos:anchor/%s}} positioned ~%d ~%d ~%d as %s if entity @s[dx=%d,dy=%d,dz=%d] at @s run " % (
        mark, -x, -y, -z, BODY, 2 * x, 2 * y, 2 * z)
    # what falls on it falls on what is seen of it: `in-…` is read two ticks later by the blow (`devices.on_the_guest`)
    def catches(name, mark, x, y, z):
        here = "execute positioned {{pos:anchor/%s}} positioned ~%d ~%d ~%d if entity @e[%%s,dx=%d,dy=%d,dz=%d,limit=1] run %s" % (mark, -x, -y, -z, 2 * x, 2 * y, 2 * z, score("in-" + mark, 1))
        guest(name, score("in-" + mark, 0), here % "type=minecraft:bat,tag=ht_hull", inside(mark, x, y, z) + score("in-" + mark, 1))
    then = lambda mark, name: "execute if %s as %s at @s run function %s" % (on("in-" + mark, "1"), BODY, fn(name))
    for n in devices.LAMPS:
        catches("light_%d" % n, "lamp-%d" % n, *devices.HALF)
        guest("lamp_%d" % n, "function " + fn("light_%d" % n), then("lamp-%d" % n, "burnt"))
    for side, rows in devices.ROLLS.items():
        for k in range(len(rows)):
            catches("row_%s_%d" % (side, k), "roll-%s-%d" % (side, k), 2, 2, 1)
            guest("cask_%s_%d" % (side, k), "function " + fn("row_%s_%d" % (side, k)), then("roll-%s-%d" % (side, k), "floored"))
    # a dish: it waits on the ground until the Guest comes by, and then the Guest waits
    for n, d in DISHES.items():
        guest("dish_%d" % n, score("dish-%d" % n, 300), "schedule function %s 5t" % fn("smells_%d" % n))
        guest("smells_%d" % n, "scoreboard players remove dish-%d %s 1" % (n, S),
              "execute unless %s run return 0" % on("dish-%d" % n, "1.."),
              inside("dish-%d" % n, 4, 4, 4) + "return run function " + fn("eats_%d" % n), "schedule function %s 5t" % fn("smells_%d" % n))
        guest("eats_%d" % n, score("dish-%d" % n, 0), score("eaten-%d" % n, 1), *held(FED, 180), here("entity.strider.eat", 2, 0.5),
              tells.cue("eats", "It bends down to the dish."), "schedule function %s 180t" % fn("licks_%d" % n))
        guest("licks_%d" % n, score("eaten-%d" % n, 0))
    # it goes under, and what it had lost is owed when it comes up
    guest("under", "execute as %s store result score hp %s run data get entity @s Health" % (BODY, S),
          "scoreboard players set owed %s %d" % (S, HEALTH), "scoreboard players operation owed %s -= hp %s" % (S, S),
          "execute if %s run %s" % (on("owed", "..9"), score("owed", 0)), score("lost", 0), score("far", 1), score("ashore", 0),
          "execute positioned {{pos:anchor/guest-shore}} if entity @a[distance=..72,gamemode=adventure] run %s" % score("far", 0),
          "execute at %s run particle minecraft:splash ~ ~3 ~ 2.6 3 2.6 0.2 500 force" % BODY,
          "execute at %s run %s" % (BODY, heard("entity.generic.splash", 2, 0.5)), "function " + fn("gone"))
    for v in OWES:
        guest("owes_%d" % v, score("pays-%d" % v, 0), "execute unless %s run return 0" % on("owed", "%d.." % v),
              "scoreboard players remove owed %s %d" % (S, v), score("pays-%d" % v, 1))
    guest("topples", "# It has fallen: what walked goes over on its back, and is water.", "function " + fn("hull_gone"),
          "execute as %s at @s rotated ~ -78 positioned ~ ~1.6 ~ run tp @s ~ ~ ~ ~ ~" % PARTS,
          "execute as @e[type=minecraft:block_display,tag=ht_guest,limit=1] at @s run function " + fn("breaks"), "schedule function %s 16t" % fn("runs_off"))
    guest("breaks", here("entity.warden.death", 2, 0.6), "particle minecraft:falling_water ~ ~3 ~ 3 2 3 0 200 force")
    guest("runs_off", "execute at @e[type=minecraft:block_display,tag=ht_guest,limit=1] run particle minecraft:splash ~ ~1 ~ 3.5 1.5 3.5 0.3 700 force",
          "execute at @e[type=minecraft:block_display,tag=ht_guest,limit=1] run " + heard("entity.generic.splash", 2, 0.5), "function " + fn("gone"))
    # while it lies there: a second passes only when somebody is by to see it
    near = "positioned {{pos:anchor/node-quay}} if entity @a[distance=..64,gamemode=adventure]"
    guest("lies", "scoreboard objectives add %s dummy" % S, score("down", 0), score("lying", 1), "schedule function %s 20t" % fn("breathes"))
    guest("breathes", score("lying", 0), "execute %s run %s" % (" ".join(LIES), score("lying", 1)),
          "execute unless %s run return 0" % on("lying", "1"), "schedule function %s 20t" % fn("breathes"),
          "execute %s run scoreboard players add down %s 1" % (near, S),
          *("execute if score down %s matches %s positioned {{pos:anchor/guest-stand}} run playsound minecraft:entity.warden.heartbeat hostile @a ~ ~4 ~ 6 %s"
            % (S, m, p) for m, p in (("%d..%d" % (STIRS, HEAVES), 0.5), ("%d.." % HEAVES, 0.9))),
          "execute if score down %s matches %d.. positioned {{pos:anchor/guest-stand}} run particle minecraft:bubble_column_up ~ ~8 ~ 5 0.3 6 0.1 60 force" % (S, STIRS),
          *endings.counted())


# --- what it does --------------------------------------------------------------------------

OWES = (160, 80, 40, 20, 10)


def cond(id, *test, subject="party", note=None):
    return {"id": "condition/" + id, "subject": subject, "test": ["if " + t for t in test], **({"note": note} if note else {})}


def always(condition, effects, needs=(), forbids=(), state=()):
    g = gate(needs, forbids, state)
    return {"id": "trigger/" + condition, "on": {"on": "when", "condition": "condition/" + condition}, "once": False, **g, "effects": effects}


def only(effect, condition):
    """The effect, only while the condition holds; whatever it already waits on stays."""
    g = effect.get("when", {})
    return dict(effect, when={**g, "requires_conditions": [*g.get("requires_conditions", []), "condition/" + condition]})


def in_state(effect, n):
    return when(effect, state=[eq("guest", n)])


def ashore(delay):
    """The body, once what it wore has run up the shore; what it had lost before it went under is taken off it again."""
    pays = [row for k, v in enumerate(OWES) for row in (
        (delay + 4 + 12 * k, [run("night/guest/owes_%d" % v)]),
        # a condition is read once a tick: what the function has just set is true two ticks on
        (delay + 6 + 12 * k, [only({"type": "damage", "amount": v, "damage_type": "generic", "audience": {"wave": "wave/guest"}}, "owes-%d" % v)]))]
    return [(delay, [{"type": "spawn-wave", "wave": "wave/guest"}, sound("entity.generic.splash", "guest-shore", 3.0, 0.5),
                     puff("splash", ("guest-shore", 0, 3, 0), 500, (2.6, 3.0, 2.6), 0.2)]),
            (delay + 2, [run("night/guest/comes")]), *pays]


def struck(t=0):
    """What it wears runs ashore, from tick `t` of a timeline."""
    return [(t, [put("guest", 2), clip("guest", "burst"), clip("beam", "turn"), sound("entity.elder_guardian.curse", "guest-stand", 6.0, 0.5),
                 sound("entity.generic.splash", "guest-stand", 6.0, 0.5)]),
            *((t + 2 * k, [puff("splash", ("guest-stand", round(7 * (k / 12) ** 2), 5, -round(21 * (k / 12) ** 2)), 160, (4.0, 2.0, 4.0), 0.3)]) for k in range(0, 12, 2)),
            *ashore(t + 24)]


def stands_again():
    """What a rest or a fall does to the fight. Before its first fall it goes back to the harbour, whole, and waits; once it
    has fallen it stays down, and the choice stays open."""
    fighting = [{"op": "at-least", "state": "state/guest", "value": 2}]
    back = [put("guest", 1), run("night/guest/fresh"), clip("guest", "wait"), {"type": "despawn-wave", "wave": "wave/guest"}]
    down = [put("guest", 4), run("night/guest/fresh"), run("night/guest/lies"), clip("guest", "lie"), {"type": "despawn-wave", "wave": "wave/guest"}]
    # the state is written last: every line before it reads it
    turn = lambda es: [*es[1:], es[0]]
    return [when(e, forbids=["guest-felled"], state=fighting) for e in turn(back)] + [when(e, ["guest-felled"], state=fighting) for e in turn(down)]


def dish_mat(n):
    a = "dish-%d" % n
    return {"id": "trigger/dish-under-lamp-%d" % n, "at": "anchor/" + a, "on": {"on": "use"}, "once": False, "audience": "presser",
            "prop": prop("white_carpet"), "answers": {"not_yet": "A mat, for a dish."}, "highlight": {"within": 6},
            **gate(["quay-fire-lit"], state=[eq("guest", 3), eq("spent-" + a, 0)]), "requires_conditions": ["condition/up-dish"],
            "effects": [put("spent-" + a, 1), clip(a, "rest"), run("night/guest/dish_%d" % n), sound("block.decorated_pot.place", a, 1.4, 1.1),
                        say("The dish is on the mat, under the lamp.", "actionbar")]}


def part():
    functions()
    hides.png("guest-body", 64, 64, lambda x, y: hides.CLEAR)
    slow = lambda seconds: [*lay(["guest"], "slowness", seconds, 6), *lay(["guest"], "weakness", seconds, 5)]
    # three coats turn 80 parts in 100 of a blow, two turn 60, the last only 20: most of what a lamp is worth is the second one
    coats = [always("guest-coat-%d" % n, lay(["guest"], "resistance", 2, a)) for n, a in ((3, 3), (2, 2), (1, 0))]
    helpers = {2: 21, 3: 43, 4: 65}  # more hands, more of it: 88 health over its own for each one after the first
    falls = [put("guest", 4), *lay(["guest"], "slowness", 1, 0), run("night/guest/fresh"), steps(
        (30, [clip("guest", "crash"), sound("entity.warden.death", "guest-stand", 6.0, 0.5)]),
        (54, [sound("entity.generic.explode", "guest-stand", 6.0, 0.5), sound("entity.generic.splash", "guest-stand", 6.0, 0.5),
              puff("splash", ("guest-stand", 0, 6, 0), 900, (8.0, 2.0, 8.0), 0.4), puff("explosion", ("guest-stand", 0, 4, 0), 8, (6.0, 2.0, 6.0))]),
        (30 + angler.TICKS["crash"], [clip("guest", "lie")]))]
    rises = [put("guest", 5), clip("guest", "rise"), sound("entity.warden.emerge", "guest-stand", 6.0, 0.6),
             say("The Guest of Honour gets up.", "subtitle"), say(" ", "title"), steps(
                 (angler.TICKS["rise"], [flag("guest-stood-again"), clip("guest", "wait")]),
                 *struck(angler.TICKS["rise"] + 30))]
    under = [put("guest", 2), run("night/guest/under"), {"type": "despawn-wave", "wave": "wave/guest"}, steps(
        (6, [only(clip("guest", "wait"), "guest-far"), only(put("guest", 1), "guest-far"),
             only(say("It has gone back into the harbour. It is waiting.", "actionbar"), "guest-far")]),
        *((t, [only(e, "guest-close") for e in es]) for t, es in ashore(40)))]
    wakes = [flag("guest-struck"), when(steps(*struck()), state=[eq("guest", 1)])]
    return {
        "quests": [quest("the-guest", 3, "Bring the Guest of Honour down.", [
            task("when", "wake-it", "bay", "Strike the Guest of Honour", "It stands in the harbour, and waits until you do.",
                 condition="condition/guest-struck", where={"anchor": "anchor/guest-stand"}, told=beat("opens", "The party strikes the Guest of Honour, and it comes ashore.")),
            task("when", "bring-it-down", "quay", "Bring the Guest of Honour down", "It is quicker than it looks. Everything you set up by day works on it too.",
                 condition="condition/guest-is-down", where={"wave": "wave/guest", "anchor": "anchor/guest-stand"}, after=["obj/wake-it"],
                 told=beat("loses", "For the first time in three hundred years, the Guest of Honour falls.", "wave/guest"))],
            "the-rush", opens=beat("arrives", "The Guest of Honour has come.", "wave/guest"),
            done=[flag("guest-felled"), steps(
                *((60 + 8 * n, [run("tide_in_%d" % n)]) for n in range(1, 9)),
                (60, [sound("entity.generic.splash", "harbour-floor", 4.0, 0.6), when(say("The water comes back.", "actionbar"), state=[eq("breakfast", 0)])]),
                (132, [flag("tide-is-in"), {"type": "despawn-wave", "wave": "wave/guest"}]),
                (150, [when(say("Maren, at the quay's edge: Well, that was something."), state=[eq("breakfast", 0)])]),
                (200, [when(say("Maren: It doesn't die, though. There's your boat."), state=[eq("breakfast", 0)])]),
                (260, [when(say("Maren: Or will you stay? There are four good chairs. As you can see, we're short of hands."), state=[eq("breakfast", 0)]), when(flag("may-end"), state=[eq("breakfast", 0)])])), put("guest", 4), steps(*BREAKS_FREE)])],
        "waves": [GUEST],
        "state": [{"id": "state/guest", "scope": "party", "initial": 0, "note": "0 not yet, 1 waits, 2 coming ashore, 3 fighting, 4 down, 5 getting up."},
                  {"id": "state/up-guest", "scope": "party", "note": "Whether its body still stands.",
                   "counts": {"of": {"wave": "wave/guest"}, "region": box("node-square", 400, 200, 400)}},
                  *({"id": "state/spent-dish-%d" % n, "scope": "party", "initial": 0, "note": "1 once it has been set down, until the party rests."} for n in DISHES)],
        "conditions": [
            {"id": "condition/guest-struck", "subject": "party", "test": [flag_set("guest-struck")]},
            {"id": "condition/guest-is-down", "subject": "party", "test": ["if " + STATE % "4.."]},
            {"id": "condition/guest-lies", "subject": "party", "test": LIES}, cond("guest-ashore", STATE % "2", "score {{score:state/up-guest}} matches 1..", on("ashore", "1")),
            cond("lost-to-the-guest", STATE % "2..3", on("beaten", "1"), note="Everybody present has died in this fight within a minute: guest/tallies."),
            cond("guest-falls", STATE % "3", "score {{score:state/up-guest}} matches 0"),
            *(cond("guest-coat-%d" % n, STATE % "3", on("beat", "1"), on("coats", str(n)), on("settled", "4..")) for n in (3, 2, 1)),
            *(cond("guest-is-struck-%d" % n, STATE % "2..3", "score @s ht_blow matches %d" % n, subject="player", note="This player has struck it where it is seen: guest/felt.") for n in range(1, hull.MOST + 1)),
            cond("guest-waits", STATE % "1"), cond("guest-is-woken", STATE % "1", on("woken", "1"), note="Struck where it is seen, in the harbour: guest/waits."),
            *(cond("guest-in-" + m, on("in-" + m, "1"), note="What falls there falls on it: guest/light, guest/row.") for m in devices.FALLS),
            *(cond("guest-hurts-%d" % n, STATE % "2..3", "score @s ht_bitten matches %d" % k, subject="player", note="A blow of its has caught this player: guest/strikes, guest/ring, guest/wave.") for k, n in HURTS.items()),
            *(cond("guest-braces-%d" % k, STATE % "3", on("brace", str(k))) for k in (1, 2)), cond("guest-rushes", STATE % "3", on("rush", "1")),
            cond("guest-mild", STATE % "2..3", on("mild", "1"), note="Its body's own blows take nothing: the bite is guest/bites. The score goes 1, 2, 1, so that this comes true again every four ticks."),
            cond("guest-dines", *["score {{score:state/guest}} matches 3"], on("held", str(FED)), on("beat", "1")),
            cond("guest-glares", STATE % "3", on("glare", "1")),
            cond("guest-forgets", STATE % "3", on("lost", "6..8"), "entity @s[gamemode=adventure]", subject="player", note="Nobody nearer for six seconds: guest/heeds."),
            cond("guest-lost", STATE % "3", on("lost", "20..")),
            cond("guest-far", on("far", "1")), cond("guest-close", on("far", "0")),
            *(cond("guest-meets-%d" % n, STATE % "3", on("guests", str(n) if n < 4 else "4..")) for n in helpers),
            *(cond("owes-%d" % v, on("pays-%d" % v, "1")) for v in OWES),
            *(cond("guest-" + n, on("lying", "1"), on("down", "%d.." % s)) for n, s in (("stirs", STIRS), ("heaves", HEAVES), ("rises", RISES)))],
        "assemblies": [
            {"id": "assembly/guest", "rig": "rig/%s-angler" % NAME, "at": {"anchor": "anchor/guest-stand", "offset": [0, angler.LIFT, 0]}, "facing": "north", "initial": "gone",
             "seen_from": 192, "hitbox": {"width": 6, "height": 12, "offset": [0, -angler.LIFT, -2]}},
            *({"id": "assembly/dish-%d" % n, "rig": "rig/%s-dish-%s" % (NAME, d), "at": {"anchor": "anchor/dish-%d" % n}, "facing": "south",
               "initial": "gone", "seen_from": 96} for n, d in DISHES.items())],
        "triggers": [
            {"id": "trigger/strike-the-guest", "on": {"on": "strike-assembly", "assembly": "assembly/guest"}, "once": False, "answers": {"not_yet": "Like hitting the sea."},
             **gate(["quay-fire-lit"]), "effects": wakes},
            always("guest-waits", [run("night/guest/moors")]), always("guest-is-woken", wakes, ["quay-fire-lit"]),
            *(dict(always("guest-is-struck-%d" % n, [{"type": "damage", "amount": n, "damage_type": "generic", "by": "actor", "audience": {"wave": "wave/guest"}}]), audience="presser")
              for n in range(1, hull.MOST + 1)),
            always("guest-ashore", [put("guest", 3)]), always("guest-falls", falls),
            *coats, always("guest-mild", lay(["guest"], "weakness", 1, 5)), always("guest-dines", slow(2)),
            always("guest-glares", lay(["guest"], "slowness", 3, 4)),
            *(dict(always("guest-hurts-%d" % n, [{"type": "damage", "amount": n, "damage_type": "generic"}]), audience="presser") for n in HURTS.values()),
            *(always("guest-braces-%d" % k, lay(["guest"], "slowness", t, 6)) for k, t in ((1, 2), (2, 1))), always("guest-rushes", lay(["guest"], "speed", 2, 0)),
            dict(always("guest-forgets", [{"type": "damage", "amount": 1, "damage_type": "generic", "by": "actor", "audience": {"wave": "wave/guest"}}]), audience="presser"),
            always("guest-lost", under), *(always("guest-meets-%d" % n, lay(["guest"], "absorption", 3600, a)) for n, a in helpers.items()),
            always("guest-lies", [run("night/guest/lies")]), always("guest-stirs", [clip("guest", "stir"), say("The water round it is moving.", "actionbar")]),
            always("guest-heaves", [clip("guest", "heave"), say("It is getting its breath back.", "actionbar")]),
            always("guest-rises", rises, forbids=["cat-hair"]),
            *(dish_mat(n) for n in DISHES)]}


def arrives():
    """The last of the townsfolk is down: it stands up in the harbour. The quay's fire is the party's own once it rests there,
    and not before: a checkpoint's reset runs for whoever comes back, and would end the fight at the first death in it."""
    return [built("guest"), *(built("dish-%d" % n) for n in DISHES), run("night/guest/fresh"), clip("guest", "rise"), put("guest", 1),
            sound("entity.warden.emerge", "guest-stand", 8.0, 0.5), steps(
                (angler.TICKS["rise"], [clip("guest", "wait"), say("Something stands up in the harbour. It smells of fish.")]),
                (angler.TICKS["rise"] + 60, [say("Maren, down on the quay: There. The guest of honour. Always so punctual.")]))]
