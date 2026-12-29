"""The sail, from the castle's top to the boat: a thing in the world, and never one in a bag, so that it cannot be doubled,
kept, burnt or drowned. Somebody carries it on their shoulders or it lies somewhere a right-click takes it up.

Whoever carries it fights with nothing (their blows are worth nought, and a shot lets it slide off), and walks a little slower.
They lay it down by crouching. A carrier who falls or leaves the game leaves it where they last stood on dry ground.
The state is a score of this town's own: `state` (0 not yet, or stowed; 1 carried; 2 it lies), and `gen`, which every hand it
passes to counts up: the carrier is the player whose own score is `gen`."""
import json, os, shutil
from acts import *
from dsl import *

S = "ht_sail"
CONTENT = os.path.join(CAMPAIGN, "content")
CARRIED, BENDS, NEAR, AT_BOAT = (1.22, -0.34), 9, 4, 7  # how high and how far behind; ticks of crouching; blocks to an enemy, to the lock
PART, BOX, GOOD, LAST = ("@e[type=minecraft:%s,tag=ht_sail_%s,limit=%d]" % x for x in (("block_display", "part", 8), ("interaction", "box", 1), ("marker", "good", 1), ("marker", "last", 1)))
SAYS = {1: "The sail is on your shoulders. Crouch to lay it down.", 2: "You can't hit anybody with both arms full of sail.",
        3: "The sail slid off your shoulders.", 4: "Not with a loaded crossbow about you. Shoot it off first."}
LOADED = "items entity @s %s minecraft:crossbow[!minecraft:charged_projectiles=[]]"
# block, size, where its middle is, over the roll's own middle
ROLL = [("white_wool", (1.5, 0.38, 0.38), (0, 0, 0)), ("stripped_spruce_log[axis=x]", (1.9, 0.1, 0.1), (0, 0.2, 0)),
        ("brown_wool", (0.1, 0.42, 0.42), (-0.45, 0, 0)), ("brown_wool", (0.1, 0.42, 0.42), (0.45, 0, 0))]


def own(name):
    return "{{own:night/sail/%s}}" % name


def write(name, *lines):
    p = os.path.join(CONTENT, "function", "night", "sail", name + ".mcfunction")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write("\n".join(lines) + "\n")


def predicate(name, doc):
    os.makedirs(os.path.join(CONTENT, "predicate"), exist_ok=True)
    with open(os.path.join(CONTENT, "predicate", name + ".json"), "w") as f:
        json.dump(doc, f, indent=1)
        f.write("\n")


def functions():
    n = lambda who, v, how="set": "scoreboard players %s %s %s %d" % (how, who, S, v)
    if_ = lambda who, m: "if score %s %s matches %s" % (who, S, m)
    flags = lambda f: {"condition": "minecraft:entity_properties", "entity": "this", "predicate": {"flags": f}}
    predicate("bends", flags({"is_sneaking": True}))
    predicate("stands", flags({"is_on_ground": True}))
    dry = "if predicate %s:stands unless block ~ ~ ~ minecraft:water" % NAME
    call = "run function "
    parts = ["summon minecraft:block_display ~ ~ ~ {Tags:[\"ht_sail_part\"],teleport_duration:1,block_state:%s,transformation:{translation:[%.3ff,%.3ff,%.3ff],"
             "left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[%.2ff,%.2ff,%.2ff]}}"
             % (state(b), *(m - d / 2 for m, d in zip(mid, size)), *size) for b, size, mid in ROLL]
    at = "execute positioned {{pos:anchor/sail}} run "
    write("begins", "# It comes down off its yard, into the arms of whoever let it down.", "scoreboard objectives add %s dummy" % S,
          "scoreboard objectives add ht_sail_says dummy", "scoreboard objectives add ht_sail_shot minecraft.used:minecraft.crossbow", "function " + own("away"),
          "# Nobody is there to take it while a scene holds everybody, or all are dead: it waits for the first who is back, unless the boat has it.",
          "execute unless entity @e[type=minecraft:player,gamemode=adventure,limit=1] unless score {{score:flag/lock-off}} matches 1 run return run schedule function %s 5t" % own("begins"),
          "execute if score {{score:flag/lock-off}} matches 1 run return 0", n("state", 1),
          *(at + p for p in parts), at + 'summon minecraft:interaction ~ ~ ~ {Tags:["ht_sail_box"],width:0f,height:0f,response:1b}',
          at + 'summon minecraft:marker ~ ~ ~ {Tags:["ht_sail_good"]}', at + 'summon minecraft:marker ~ ~ ~ {Tags:["ht_sail_last"]}',
          "execute positioned {{pos:anchor/sail}} as @e[type=minecraft:player,gamemode=adventure,sort=nearest,limit=1] " + call + own("taken"), "function " + own("keeps"))
    write("away", "# Stowed in the boat, or not begun.", *("kill " + who.split(",limit")[0] + "]" for who in (PART, BOX, GOOD, LAST)), *(n(k, 0) for k in ("state", "boat", "clock", "says", "bends")))
    write("taken", "# As whoever takes it up.", *("execute if %s run return run function %s" % (LOADED % slot, own("refused")) for slot in ("container.*", "weapon.offhand")), n("gen", 1, "add"), "scoreboard players operation @s %s = gen %s" % (S, S), n("state", 1), n("bends", -1000),
          "scoreboard players set @s ht_sail_shot 0", "data modify entity %s width set value 0f" % BOX, "data modify entity %s height set value 0f" % BOX,
          "execute as %s run data modify entity @s Glowing set value 0b" % PART, "scoreboard players set @s ht_sail_says 1", n("says", 100),
          "execute at @s run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 0.7", "schedule function %s 10t" % own("hush"))
    write("refused", "scoreboard players set @s ht_sail_says 4", "schedule function %s 10t" % own("hush"))
    write("keeps", "# Every tick, from the castle to the boat.", "execute unless %s run return 0" % if_("state", "1..")[3:], n("gen", 0, "add"), n("here", 0), n("clock", 1, "add"),
          "execute %s run scoreboard players remove says %s 1" % (if_("says", "1.."), S),
          "execute as @e[type=minecraft:player,gamemode=adventure,limit=20] run scoreboard players add @s %s 0" % S,
          "execute %s as @e[type=minecraft:player,gamemode=adventure,limit=20] if score @s %s = gen %s at @s %s" % (if_("state", "1"), S, S, call + own("carried")),
          "execute %s %s at %s %s" % (if_("state", "1"), if_("here", "0"), GOOD, call + own("down")),
          "execute %s as %s on target %s" % (if_("state", "2"), BOX, call + own("taken")), "data remove entity %s interaction" % BOX,
          "execute %s run %s" % (if_("clock", "10.."), n("clock", 0)), n("boat", 0),
          "execute positioned {{pos:anchor/lock}} if entity %s run %s" % (PART[:-1] + ",distance=..%d]" % AT_BOAT, n("boat", 1)),
          "schedule function %s 1t" % own("keeps"))
    foes = ["execute unless %s if entity @e[type=minecraft:%s,distance=..%d] run %s" % (if_("says", "1..")[3:], e, NEAR, call[4:] + own("warned")) for e in ("zombie", "husk", "drowned")]
    write("carried", "# As the carrier, where they are: it lies over their shoulders, and they are slow and harmless.", n("here", 1),
          "execute rotated ~ 0 positioned ^ ^%s ^%s run tp %s ~ ~ ~ ~ 0" % (*CARRIED, PART),
          *("execute %s run effect give @s minecraft:%s 2 %d true" % (if_("clock", "1"), e, a) for e, a in (("weakness", 9), ("mining_fatigue", 9), ("slowness", 0))),
          "# Where it will lie if they fall: where they last stood dry, half a second ago or more.",
          "execute %s %s run tp %s %s" % (if_("clock", "5"), dry, GOOD, LAST), "execute %s %s run tp %s ~ ~ ~" % (if_("clock", "5"), dry, LAST),
          *foes, "execute unless predicate %s:bends run %s" % (NAME, n("bends", 0)), "execute if predicate %s:bends run %s" % (NAME, n("bends", 1, "add")),
          "execute %s %s" % (if_("bends", "%d.." % BENDS), call + own("laid")),
          "execute if score @s ht_sail_shot matches 1.. " + call + own("slides"))
    write("warned", "scoreboard players set @s ht_sail_says 2", n("says", 300), "schedule function %s 10t" % own("hush"))
    write("slides", "# Nobody shoots with it on their shoulders.", "scoreboard players set @s ht_sail_shot 0", "scoreboard players set @s ht_sail_says 3",
          "schedule function %s 10t" % own("hush"), "function " + own("laid"))
    write("laid", "# As the carrier, where they stand; over water or in the air, where they last stood.",
          "execute %s run return run function %s" % (dry, own("down")), "execute at %s %s" % (GOOD, call + own("down")))
    write("down", "# Here.", n("gen", 1, "add"), n("state", 2), n("bends", 0), "execute rotated ~ 0 run tp %s ~ ~0.2 ~ ~ 0" % PART, "tp %s ~ ~ ~" % BOX,
          "data modify entity %s width set value 1.5f" % BOX, "data modify entity %s height set value 0.6f" % BOX,
          "execute as %s run data modify entity @s Glowing set value 1b" % PART, "execute at %s run playsound minecraft:block.wool.place neutral @a ~ ~ ~ 1.4 0.6" % BOX)
    write("had_back", "# As whoever asks for it at the guest list.", "execute %s %s" % (if_("state", "2"), call + own("taken")))
    write("hush", "scoreboard players set @a ht_sail_says 0")


def state(block):
    name, _, rest = block.partition("[")
    props = ",Properties:{%s}" % ",".join('%s:"%s"' % tuple(p.split("=")) for p in rest[:-1].split(",")) if rest else ""
    return '{Name:"minecraft:%s"%s}' % (name, props)


def part():
    shutil.rmtree(os.path.join(CONTENT, "function", "night", "sail"), ignore_errors=True)
    functions()
    test = lambda id, subject, *t: {"id": "condition/" + id, "subject": subject, "test": list(t), "note": "content/function/night/sail/keeps keeps it."}
    return {
        "conditions": [{"id": "condition/the-sail-is-had", "subject": "party", "test": [flag_set("have-the-sail")]},
                       test("the-sail-is-by-the-boat", "party", "if score boat %s matches 1" % S), test("the-sail-lies", "party", "if score state %s matches 2" % S),
                       *(test("sail-says-%d" % k, "player", "if score @s ht_sail_says matches %d" % k) for k in SAYS)],
        "triggers": [{"id": "trigger/the-sail-is-had", "on": {"on": "when", "condition": "condition/the-sail-is-had"}, "once": True, "effects": [run("night/sail/begins")]},
                     *({"id": "trigger/sail-says-%d" % k, "on": {"on": "when", "condition": "condition/sail-says-%d" % k}, "once": False, "audience": "presser",
                        "effects": [say(text, "actionbar")]} for k, text in SAYS.items())],
        "plays": [{"id": "play/the-sail-is-by-the-boat", "given": gate(["have-the-sail", "the-town-is-a-ruin"]), "steps": [{"do": "wait", "ticks": 20}, {"do": "go", "to": "anchor/at-the-lock"}],
                   "then": {"condition": "condition/the-sail-is-by-the-boat"}, "within": 100, "note": "Whoever is nearest when it comes down has it on their shoulders."}]}
