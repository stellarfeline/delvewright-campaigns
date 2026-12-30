"""Where the Guest of Honour is hit: where it is seen.

The body the game walks is a tall narrow one in the middle of what is drawn, and the game lets no body be long or lean. So
what is drawn carries unseen, soundless bodies of its own that stand in its flesh and turn with it: a bat is the one that
neither pushes nor is pushed, nor stops anybody, and takes a blade, a spear and a bolt like anything alive. They count
for nothing: what one of them loses is read, and dealt to the Guest itself as one blow from whoever struck, so its
coats, its health and its half second between two blows stay its own.

`FLESH` is where they stand, along the body's own axes (`fit_hull.py` chose and measures them): `((aside, up, ahead), scale)`."""
import hides
from devices import S, write
from dsl import NAME

PAIRS = [((2.5, 3.8, -1.0), 4.4), ((2.5, 3.8, -4.0), 4.4), ((1.5, 6.3, -4.0), 4.4), ((1.5, 4.8, 0.5), 4.4), ((2.5, 5.3, -3.5), 4.4),
         ((1.0, 3.8, -5.5), 4.4), ((2.5, 3.8, -2.5), 4.4), ((1.5, 2.8, 0.5), 2.4), ((2.0, 7.0, 1.0), 2.4), ((1.5, 1.8, -2.5), 2.4), ((2.5, 5.3, -1.5), 4.4)]
MIDDLE = [((0, 4.8, 1.0), 4.4), ((0, 1.8, -4.5), 2.4), ((0, 6.8, -2.5), 4.4), ((0, 2.8, 0), 4.4), ((0, 5.3, -6.0), 4.4), ((0, 1.8, -2.5), 4.4)]
OWN = ["scoreboard objectives add %s dummy" % s for s in ("ht_blow", "ht_struck", "ht_by", "ht_wall", "ht_had")]
FLESH = MIDDLE + [((s * x, y, z), k) for (x, y, z), k in PAIRS for s in (1, -1)]
HIGH = 0.9  # of a body of scale 1
WHOLE = 1024  # the most health the game gives: no blow ends one
MOST = 40  # the heaviest blow that is told apart
TEXTURE = {"id": "hull-body", "replaces": "minecraft:entity/bat", "license": {
    "source": "original", "spdx": "original", "note": "An empty 32x32 picture: nobody sees the bodies the Guest is struck on, a spectator neither."}}


def fn(name):
    return "{{own:night/guest/%s}}" % name


def every(tag, *more):
    return "@e[type=minecraft:bat,tag=%s,%slimit=%d]" % (tag, "".join(m + "," for m in more), 2 * len(FLESH))


def places(tag, size):
    """The lines that put each where it belongs, from the foot of what is drawn and turned as it is."""
    return ["execute positioned ^%g ^%g ^%g positioned ~ ~%g ~ run tp @e[type=minecraft:bat,tag=%s_%d,limit=1] ~ ~ ~" % (
        x * size, y * size, z * size, -round(HIGH * scale * size / 2, 3), tag, k) for k, ((x, y, z), scale) in enumerate(FLESH)]


def made(tag, size, anchor):
    """The lines that make it, all on the mark."""
    return ["execute positioned {{pos:anchor/%s}} run summon minecraft:bat ~ ~ ~ {Tags:[\"%s\",\"%s_%d\"],NoAI:1b,Silent:1b,NoGravity:1b,PersistenceRequired:1b,BatFlags:0b,Health:%df,"
            "attributes:[{id:\"minecraft:max_health\",base:%d},{id:\"minecraft:scale\",base:%g},{id:\"minecraft:knockback_resistance\",base:1}],"
            "active_effects:[{id:\"minecraft:invisibility\",amplifier:0b,duration:-1,show_particles:0b}]}" % (
                anchor, tag, tag, k, WHOLE, WHOLE, scale * size) for k, (_, scale) in enumerate(FLESH)]


def gone(tag):
    """Down out of sight and hearing first."""
    return ["execute as %s at @s run tp @s ~ -128 ~" % every(tag), "kill " + every(tag)]


def felt(tag):
    return ["scoreboard players set hurt %s 0" % S, "execute as %s run function %s" % (every(tag), fn("feels")),
            "# Half of what they have is gone: they are made whole, which moves that time as well.",
            "execute if score hurt %s matches 1 as %s run data modify entity @s Health set value %df" % (S, every(tag), WHOLE),
            "execute if score hurt %s matches 1 as %s store result score @s ht_by run data get entity @s HurtByTimestamp" % (S, every(tag)),
            "execute if score hurt %s matches 1 run scoreboard players set %s ht_had %d" % (S, every(tag), 2 * WHOLE)]


def functions():
    hides.png("hull-body", 32, 32, lambda x, y: hides.CLEAR)
    write("guest/carried", "# What walks over the body, put where the last line says and turned as it says; and what of it is struck.",
          "tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~",
          *places("ht_hull", 1),
          "# Whoever has their head in it still reaches what is in front of them.",
          "execute as @a[distance=..16,gamemode=adventure] at @s anchored eyes positioned ^ ^ ^ as %s positioned ~-1 ~-1 ~-1 if entity @s[dx=0,dy=0,dz=0] at @s run tp @s ~ ~40 ~"
          % every("ht_hull", "dx=0", "dy=0", "dz=0"))
    write("guest/hull", "# The bodies it is struck on: the next step puts each in its place.", *made("ht_hull", 1, "guest-shore"))
    write("guest/hull_gone", *gone("ht_hull"))
    write("guest/feels", "# As one of them: what it has lost, to the nearest whole, is a blow by whoever struck it.",
          "execute store result score has %s run data get entity @s Health 2" % S,
          "scoreboard players operation lost %s = @s ht_had" % S, "scoreboard players operation lost %s -= has %s" % (S, S), "scoreboard players operation @s ht_had = has %s" % S,
          "execute unless score lost %s matches 1.. run return 0" % S, "execute if score has %s matches ..%d run scoreboard players set hurt %s 1" % (S, WHOLE, S),
          "execute store result score now %s run time query gametime" % S, "scoreboard players operation since %s = now %s" % (S, S),
          "# In a wall the game takes 1 from it twice a second, and that is nobody's blow: the time anybody last struck it has not moved.",
          "execute store result score stamp %s run data get entity @s HurtByTimestamp" % S, "scoreboard players add @s ht_by 0",
          "execute if score stamp %s = @s ht_by run return run scoreboard players operation @s ht_wall = now %s" % (S, S),
          "scoreboard players operation @s ht_by = stamp %s" % S,
          "scoreboard players set two %s 2" % S, "scoreboard players operation lost %s /= two %s" % (S, S),
          "execute unless score lost %s matches 1.. run scoreboard players set lost %s 1" % (S, S),
          "# Within half a second of another loss it only loses what this one has over that: the blow is both.",
          "scoreboard players operation since %s -= @s ht_wall" % S, "execute if score since %s matches ..9 run scoreboard players add lost %s 1" % (S, S),
          "scoreboard players operation since %s = now %s" % (S, S), "scoreboard players operation since %s -= @s ht_struck" % S,
          "execute if score since %s matches ..9 run scoreboard players operation lost %s += @s ht_blow" % (S, S),
          "execute if score lost %s matches %d.. run scoreboard players set lost %s %d" % (S, MOST, S, MOST),
          "scoreboard players operation @s ht_struck = now %s" % S, "scoreboard players operation @s ht_blow = lost %s" % S,
          "execute on attacker if entity @s[type=minecraft:player] run scoreboard players operation @s ht_blow > lost %s" % S)
    write("guest/felt", "# Every two ticks: the blow of each of the party's, the heaviest of what it struck at once.",
          "scoreboard players set @a ht_blow 0", *felt("ht_hull"))
    # the one in the harbour: twice as big, standing still, whole while it waits
    write("guest/moors", "# It waits in the harbour, and is struck where it is seen there too.", "scoreboard objectives add %s dummy" % S, *OWN,
          "scoreboard players set by %s 0" % S, "scoreboard players set woken %s 0" % S, "function " + fn("unmoored"), "schedule function %s 2t" % fn("waits"))
    write("guest/unmoored", *gone("ht_moored"))
    write("guest/moored", "# Once somebody has been by for a second, and only if they are not all there.", "function " + fn("unmoored"), *made("ht_moored", 2, "guest-stand"),
          "execute positioned {{pos:anchor/guest-stand}} rotated 180 0 run function " + fn("moored_here"))
    write("guest/moored_here", *places("ht_moored", 2))
    write("guest/waits", "# While it stands and waits.", "scoreboard players set woken %s 0" % S,
          "execute unless score {{score:state/guest}} matches 1 run return run function " + fn("unmoored"), "schedule function %s 2t" % fn("waits"),
          "execute positioned {{pos:anchor/guest-stand}} unless entity @a[distance=..72] run return run scoreboard players set by %s 0" % S,
          "scoreboard players add by %s 1" % S, "execute if score by %s matches 21.. run scoreboard players set by %s 11" % (S, S),
          "execute store result score moored %s if entity %s" % (S, every("ht_moored")),
          "execute if score by %s matches 10 unless score moored %s matches %d run function %s" % (S, S, len(FLESH), fn("moored")),
          "scoreboard players set @a ht_blow 0", *felt("ht_moored"),
          "execute if entity @a[scores={ht_blow=1..}] run scoreboard players set woken %s 1" % S)
