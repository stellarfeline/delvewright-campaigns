"""The bodies at the long table and what each does, tick by tick, written as this campaign's own functions under
`content/function/day/`. A `Timeline` is one function run every tick: a clock, and a line for each thing on it.

Every body is made here and carries the tag `ht_day`; `strike` takes them all away. Placed from the table's mark."""
import math, os, shutil
import faces
from dsl import CAMPAIGN, NAME
from table import *

S = "ht_day"  # the day's own objective, and the tag of every body it makes
ROOT = os.path.join(CAMPAIGN, "content", "function", "day")
shutil.rmtree(ROOT, ignore_errors=True)


def write(name, lines):
    path = os.path.join(ROOT, name + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")


def own(name):
    return "{{own:day/%s}}" % name


def placed(line, anchor="table"):
    return "execute positioned {{pos:anchor/%s}} run %s" % (anchor, line)


def one(tag, kind="mannequin"):
    return "@e[type=minecraft:%s,tag=%s_%s,limit=1]" % (kind, S, tag)


def heard(name, volume=1.0, pitch=1.0):
    """A sound at everybody's own ear, wherever their eyes are."""
    return "execute as @a at @s run playsound minecraft:%s record @s ~ ~ ~ %s %s" % (name, volume, round(pitch, 3))


# who sits where; Maren stands by the party
SIT = {"elin": (117, NORTH), "oskar": (122, NORTH), "vidar": (125, NORTH), "magnhild": (128, NORTH), "bernt": (131, NORTH),
       "sanna": (114, SOUTH), "torvald": (117, SOUTH), "inga": (131, SOUTH)}
MAREN = "hedda"
MAREN_AT = (118.6, 238.66)  # behind the party's shoulder, between two chairs
FACE_LIGHT = (118, 87, 239)
HEADS = (118.0, TOP + 0.2, 240.5)


def texture(who, face):
    return '{texture:"delvewright:npc/%s/%s",model:"%s"}' % (NAME, who if face == "plain" else who + "-" + face, faces.TABLE[who][0])


def made(tag, kind, x, y, z, yaw, data):
    """A body is made at the mark, then put exactly in place."""
    return [placed('summon minecraft:%s ~ ~ ~ {%sTags:["%s","%s_%s"]}' % (kind, data, S, S, tag)),
            placed("tp %s %s %s 0" % (one(tag, kind), at(x, y, z), yaw))]


def body(tag, who, face, x, y, z, yaw):
    return made(tag, "mannequin", x, y, z, yaw, "profile:%s,immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,"
                "hide_description:1b," % texture(who, face))


def seat_z(z):
    return z + (0.72 if z == NORTH else 0.28)


def yaw_to(x0, z0, x1, z1):
    return math.degrees(math.atan2(-(x1 - x0), z1 - z0))


def look(who, x, y, z):
    sx, sz = SIT[who]
    px, py, pz = sx + 0.5, WALK + 1.35, seat_z(sz)
    return "rotate %s %.1f %.1f" % (one(who), yaw_to(px, pz, x, z), math.degrees(math.atan2(py - y, math.hypot(x - px, z - pz))))


def all_look(x, y, z):
    return [look(w, x, y, z) for w in SIT]


def wear(who, face):
    return "data modify entity %s profile set value %s" % (one(who), texture(who, face))


class Timeline:
    def __init__(self, name, length):
        self.name, self.length, self.rows = name, length, {}

    def on(self, tick, *lines):
        self.rows.setdefault(int(tick), []).extend(lines)
        return self

    def save(self):
        assert max(self.rows) <= self.length, self.name
        clock, tick = "%s_t %s" % (self.name, S), own(self.name + "_tick")
        write(self.name, ["# %s: from its first tick." % self.name, "scoreboard objectives add %s dummy" % S,
                          "scoreboard players set %s -1" % clock, "function " + tick])
        out = ["# %s: one tick of it. Written by design/generator/stagecraft.py." % self.name, "scoreboard players add %s 1" % clock]
        for t in sorted(self.rows):
            out += ["execute if score %s matches %d run %s" % (clock, t, line) for line in self.rows[t]]
        out.append("execute if score %s matches ..%d run schedule function %s 1t" % (clock, self.length, tick))
        write(self.name + "_tick", out)


# --- the table ---------------------------------------------------------------------

def bodies():
    write("strike", ["# Everybody at the table, gone.", "kill @e[type=!minecraft:player,tag=%s]" % S])
    out = ["# Everybody takes a seat, in their own faces.", "scoreboard objectives add %s dummy" % S, "function " + own("strike")]
    for w, (x, z) in SIT.items():
        out += made("seat_" + w, "item_display", x + 0.5, WALK + 0.48, seat_z(z), 0, "")
        out += body(w, w, "plain", x + 0.5, WALK + 0.48, seat_z(z), 0 if z == NORTH else 180)
        out.append("ride %s mount %s" % (one(w), one("seat_" + w, "item_display")))
    out += body(MAREN, MAREN, "plain", 112.5, WALK, 238.5, -90)
    write("seated", out)
    write("cat", ["# The cat, on the party's own chair."] + made(
        "cat", "cat", CHAIR[0] + 0.5, WALK + 0.5, CHAIR[1] + 0.45, 30,
        'variant:"minecraft:british_shorthair",NoAI:1b,Silent:1b,Invulnerable:1b,NoGravity:1b,PersistenceRequired:1b,Sitting:1b,'))


# --- supper: the camera's own scene ---------------------------------------------------

# a jig, two bars of six and round again: (tick, semitones over F sharp, on which the whole band plays)
JIG = [(0, 8), (4, 12), (8, 15), (12, 12), (16, 15), (20, 20), (24, 17), (28, 13), (32, 17), (36, 15), (40, 12), (44, 8),
       (48, 10), (52, 13), (56, 17), (60, 15), (64, 12), (68, 15), (72, 13), (76, 12), (80, 10), (84, 8)]


def note(name, n, volume=0.7):
    return heard("block.note_block." + name, volume, 2 ** ((n - 12) / 12))


RING = (127.5, 232.7, 2.0)  # the dancers' ring, on the open paving north of the table
DANCERS = ["elin", "vidar", "sanna", "oskar", "inga", "torvald"]


THANKS = [("lamps-hung", "Lamps hung by our guests"), ("barrels-up", "Barrels rolled by our guests"),
          ("weapons-sharp", "Knives sharpened by our guests"), ("bell-mended", "Bell mended by our guests"),
          ("dishes-cooked", "Dinner cooked by our guests"), ("oil-carried", "Lighthouse lit by our guests")]


def supper(a, end):
    """`a`: the tick each of its shots starts on: the table, the chair, the dance, the street, the black."""
    t = Timeline("supper", end)
    t.on(0, "function " + own("seated"), *all_look(122.5, TOP + 0.2, 240.5))
    for k, (w, *p) in enumerate((("oskar", 118.0, 86, 240.5), ("vidar", 123, 86, 238), ("elin", 122.5, 86, 237.7), ("sanna", 117.5, 86, 243))):
        t.on(a[0] + 30 + 18 * k, look(w, *p))
    # they dance: six of them round a ring, a hop on every beat, and the chairs they left stand empty
    cx, cz, r = RING
    for w in DANCERS:
        t.on(a[2], "kill " + one(w))
    n, first = a[3] - a[2], []
    for k, w in enumerate(DANCERS):
        for i in range(0, n + 60, 2):
            turn = 2 * math.pi * (k / len(DANCERS) + i / 150)
            x, z = cx + r * math.cos(turn), cz + r * math.sin(turn)
            if not i:
                first += body("dance_" + w, w, "plain", x, WALK, z, 0)
            hop = 0.28 * abs(math.sin(math.pi * i / 12))
            t.on(a[2] + i, placed("tp %s %s %.0f 0" % (one("dance_" + w), at(x, WALK + hop, z), yaw_to(x, z, cx, cz))))
    for start in (a[0] + 60, a[0] + 156, a[2], a[2] + 96, a[2] + 192):
        for at_, n_ in JIG:
            if start + at_ < a[4] - 14:
                t.on(start + at_, note("flute", n_, 0.55 if start < a[2] else 0.9))
                if start >= a[2] and at_ % 12 == 0:
                    t.on(start + at_, note("bass", (n_ - 8) % 12, 0.8), note("snare", 12, 0.25))
    write("dancers", ["# Six of them, in a ring."] + first)
    t.rows[a[2]].insert(0, "function " + own("dancers"))
    # the credits thank the party for what it did today, and for nothing else
    for k, (f, words) in enumerate(THANKS):
        t.on(a[3] + 34 + 10 * k, 'execute if score {{score:flag/%s}} matches 1 run title @a subtitle "%s"' % (f, words))
    # black. The town goes on, close by, with nobody left to be nice to
    b = a[4]
    t.on(b, "function " + own("strike"))
    t.on(b + 22, heard("block.grindstone.use", 0.9, 0.8))
    t.on(b + 40, heard("item.trident.hit_ground", 0.6, 1.7))
    t.on(b + 52, heard("block.grindstone.use", 0.7, 1.1))
    t.save()


def wake(length, line):
    """In your own eyes: every one of them leaning in with a napkin on, and Maren at your collar."""
    t = Timeline("wake", length)
    m = one(MAREN)
    t.on(0, "function " + own("seated"), "function " + own("faces/smiling"), *all_look(*HEADS))
    t.on(2, placed("tp %s %s 0 26" % (m, at(MAREN_AT[0], WALK, MAREN_AT[1]))),
         "execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing " + at(MAREN_AT[0] + 0.6, TOP + 0.55, MAREN_AT[1]))
    for k, tug in enumerate((26, 44, 60)):  # she sees to the party's collar
        for i, d in enumerate((0.06, 0.14, 0.18, 0.10, 0.04, 0.0)):
            t.on(tug + i, placed("tp %s %s 0 30" % (m, at(MAREN_AT[0], WALK, MAREN_AT[1] + d))))
        t.on(tug, "execute at %s run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 %.1f" % (m, 1.3 - 0.1 * k))
    t.on(line, "rotate %s -20 24" % m)
    # out at sea, something: they all turn their heads to it at once
    t.on(length - 34, heard("block.bell.use", 1.0, 0.5), *all_look(122, 80, 400), "rotate %s 0 6" % m)
    t.on(length - 14, heard("block.bell.use", 0.8, 0.5))
    t.save()


def fall(a, end):
    """`a`: the shot down the street, the shot along the row of faces."""
    t = Timeline("fall", end)
    t.on(a[1] - 1, *all_look(122.5, TOP + 1.0, 242.5))
    row = ["elin", "oskar", "vidar", "magnhild", "bernt"]
    for k, w in enumerate(row):  # one after another down the row, the pretty face goes
        t.on(a[1] + 14 + 11 * k, wear(w, "peeled"), "execute at %s run particle minecraft:falling_water ~ ~0.9 ~ 0.2 0.2 0.2 0 24" % one(w),
             "execute at %s run playsound minecraft:block.honey_block.break hostile @a ~ ~ ~ 1.6 0.6" % one(w))
    t.on(a[1] + 70, "function " + own("faces/peeled"), *all_look(*HEADS), heard("entity.warden.heartbeat", 1.0, 0.8))
    t.save()


def loose():
    """The lamp has come down: whoever sat by it burns, and the party's four places are a way out."""
    write("burn", ["# Everybody at the table goes up with it."] + [
        "execute at @e[type=minecraft:mannequin,tag=%s] run particle minecraft:%s ~ ~0.8 ~ 0.3 0.5 0.3 %s %d" % (S, p, v, n)
        for p, v, n in (("flame", 0.05, 40), ("large_smoke", 0.02, 16))] + [
        "execute at @e[type=minecraft:mannequin,tag=%s] run playsound minecraft:entity.zombie.death hostile @a ~ ~ ~ 0.8 0.6" % S,
        "function " + own("strike")])


# --- the blades ---------------------------------------------------------------------------

BLADES = ("trident", "iron_axe", "iron_sword", "crossbow")
SINGS, SPOILT, WANTED = 40, 80, 4  # ticks on the stone: it sings, and it is ground away


def whet():
    """The grindstone: press to lay a blade on it, press again while it sings. Four good edges."""
    stone = "forge-anvil"
    around = "execute positioned {{pos:anchor/%s}} run " % stone
    say = lambda text: 'title @a[distance=..12] actionbar "%s"' % text
    write("whet/press", ["# A press on the grindstone: a blade goes on, or comes off.", "scoreboard objectives add %s dummy" % S,
                         "scoreboard players add blades %s 0" % S, "scoreboard players add on %s 0" % S, "scoreboard players add heat %s 0" % S,
                         "execute if score on %s matches 1 run return run function %s" % (S, own("whet/off")),
                         "function " + own("whet/on")])
    write("whet/on", ["scoreboard players set on %s 1" % S, "scoreboard players set heat %s 0" % S,
                      around + "playsound minecraft:item.trident.hit_ground block @a ~ ~ ~ 1 1.2", around + say("Wait for it to sing..."),
                      "function " + own("whet/tick")])
    t = ["execute unless score on %s matches 1 run return 0" % S, "scoreboard players add heat %s 1" % S]
    for k in range(1, SPOILT, 8):
        t.append("execute if score heat %s matches %d positioned {{pos:anchor/%s}} run playsound minecraft:block.grindstone.use block @a ~ ~ ~ 0.8 %.2f"
                 % (S, k, stone, 0.6 + 0.9 * min(k, SINGS) / SINGS))
    t += [around + "particle minecraft:crit ~ ~1.1 ~ 0.15 0.1 0.15 0.3 3",
          "execute if score heat %s matches %d positioned {{pos:anchor/%s}} run %s" % (S, SINGS, stone, say("Now!")),
          "execute if score heat %s matches %d.. positioned {{pos:anchor/%s}} run particle minecraft:electric_spark ~ ~1.1 ~ 0.2 0.2 0.2 0.4 6" % (S, SINGS, stone)]
    for k in range(SINGS, SPOILT, 6):
        t.append("execute if score heat %s matches %d positioned {{pos:anchor/%s}} run playsound minecraft:block.amethyst_block.chime block @a ~ ~ ~ 1.6 1.8"
                 % (S, k, stone))
    t += ["execute if score heat %s matches %d.. run return run function %s" % (S, SPOILT, own("whet/spoilt")),
          "schedule function %s 1t" % own("whet/tick")]
    write("whet/tick", ["# A blade on the stone, one tick of it."] + t)
    write("whet/spoilt", ["scoreboard players set on %s 0" % S, around + "playsound minecraft:entity.item.break block @a ~ ~ ~ 1 0.8",
                          around + say("Too long. Lay it on again.")])
    write("whet/off", ["scoreboard players set on %s 0" % S,
                       "execute if score heat %s matches ..%d positioned {{pos:anchor/%s}} run %s" % (S, SINGS - 1, stone, say("Too soon. Lay it on again.")),
                       "execute if score heat %s matches ..%d run return 0" % (S, SINGS - 1),
                       "scoreboard players add blades %s 1" % S,
                       around + "playsound minecraft:block.anvil.use block @a ~ ~ ~ 0.5 1.8"]
          + ["execute if score blades %s matches %d positioned {{pos:anchor/%s}} run %s" % (S, n, stone, say(
              "That's an edge. %d to go." % (WANTED - n) if n < WANTED else "That's the last of them.")) for n in range(1, WANTED + 1)])
    write("whet/racked", ["# The four of them, bright, on the rack in the square."] + [
        placed('summon minecraft:item_display ~ ~1 ~ {Tags:["ht_blade"],item:{id:"minecraft:%s",components:{"minecraft:enchantment_glint_override":true}},'
               'transformation:{translation:[0f,0.05f,0.32f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[1f,1f,1f]},item_display:"fixed",brightness:{block:12,sky:15}}' % b, "rack-%d" % (n + 1)) for n, b in enumerate(BLADES)])


# --- blocks a dated beat lays ---------------------------------------------------------------

def blocks():
    x0, x1 = PLACES
    bx, by, bz = BASE
    cell = lambda x, y, z: " ".join("~%d" % d if d else "~" for d in (x - bx, y - by, z - bz))
    write("sink", ["# The party's four places in the table, a step lower than the paving: as deep as a chin."] + [
        placed("setblock %s minecraft:dark_oak_slab[type=bottom,waterlogged=false]" % cell(x, WALK - 1, MID)) for x in range(x0, x1 + 1)])
    write("cleared", ["# The settings round the party's places are gone: it is laid there itself."] + [
        placed("setblock %s minecraft:air" % cell(x, TOP, z)) for x, z in sorted(CROWDED)] + [
        "# The table lamp's light, low enough to see a face by.", placed("setblock %s minecraft:light[level=15,waterlogged=false]" % cell(*FACE_LIGHT))])
    write("hold", ["# Tied: a panel in each place, and nowhere to put a foot."] + [
        placed("setblock %s minecraft:iron_trapdoor[facing=east,half=bottom,open=true,powered=false,waterlogged=false]" % cell(x, WALK, MID))
        for x in range(x0, x1 + 1)])
    write("free", ["# The ropes have burnt through, and the south side of the table with them."] + [
        placed("setblock %s minecraft:air" % cell(x, WALK, z)) for x in range(x0, x1 + 1) for z in (MID, MID + 1)] + [
        placed("setblock %s minecraft:air" % cell(*FACE_LIGHT))])
    for n in range(1, 6):
        write("lamps/lit_%d" % n, [placed("setblock ~ ~4 ~ minecraft:light[level=15,waterlogged=false]", "lamp-%d" % n)])
    write("lamps/lit_table", [placed("setblock ~1 ~-1 ~ minecraft:light[level=15,waterlogged=false]", "table-lamp")])
    write("lamps/out_table", [placed("setblock ~1 ~-1 ~ minecraft:air", "table-lamp")])
    write("bell/rope", ["# The rope, up into the tower."] + [
        placed("setblock ~ ~%d ~ minecraft:iron_chain[axis=y,waterlogged=false]" % k, "bell-rope") for k in range(1, 5)])


for _f in ("smiling", "peeled"):
    write("faces/" + _f, [wear(w, _f) for w in faces.TABLE])
bodies()
blocks()
whet()
loose()
