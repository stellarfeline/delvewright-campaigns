"""The bodies of the scene and what each does, tick by tick: this campaign's own functions, `day/breakfast/…`.

She is a body the content makes (`ht_day_kelda`), so the content may walk, turn and seat her; those at the table are
`stagecraft.seated`. `kelda-clicks` counts the times she has been touched while the party can do nothing else; left alone for
a while she goes on by herself, so that the scene ends whoever is there to see it."""
import math
import stagecraft as sc
from acts import starts
from catscene import coat, rigs
from table import BASE, MID, PLACES, TOP, WALK, at
from stagecraft import S, Timeline, heard, one, own, placed, write, yaw_to

CAT, MAREN = one("kelda", "cat"), one(sc.MAREN)
HELD = (PLACES[1] + 0.5, TOP + 0.12, MID + 0.5)       # the first of the party: its eyes
BESIDE = (HELD[0] + 1.35, float(TOP), MID + 0.75)     # where she sits down
CHAIR = (114.5, WALK + 1.0, 238.35)                   # the party's own chair, by daylight
PATIENCE = 400                                        # ticks before she goes on unasked
SHAKES = (129.6, 238.25)                              # where Maren stands when she speaks
DISHES = {"chicken": 122, "stew": 125, "cakes": 128}  # the column each stands in
LANE = 239.72                                         # the row she walks down, behind the dishes
HEAD = (131.62, 240.72)                               # where she sits at the head of the table


def f(name):
    return "breakfast/" + name


def call(name):
    return "function " + own(f(name))


def score(name, v):
    return "scoreboard players set kelda-%s %s %d" % (name, S, v)


def at_her(sound, volume=1.0, pitch=1.0):
    return "execute at %s run playsound minecraft:%s neutral @a ~ ~ ~ %s %s" % (CAT, sound, volume, pitch)


def turn_party(x, y, z):
    return "execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing " + at(x, y, z)


def summoned(x, y, z, yaw, sitting):
    return sc.made("kelda", "cat", x, y, z, yaw, 'variant:"minecraft:british_shorthair",NoAI:1b,Silent:1b,Invulnerable:1b,NoGravity:1b,'
                   'PersistenceRequired:1b,Sitting:%db,' % sitting)


class Cat:
    """She, on a timeline: where she is, which way she faces, her head's tilt."""

    def __init__(self, line, x, z, yaw, y=float(TOP)):
        self.line, self.x, self.y, self.z, self.yaw, self.pitch, self.t = line, x, y, z, yaw, 0.0, 0

    def put(self):
        self.line.on(self.t, placed("tp %s %s %.1f %.1f" % (CAT, at(self.x, self.y, self.z), self.yaw, self.pitch)))
        return self

    def wait(self, ticks):
        self.t += ticks
        return self

    def until(self, tick):
        assert tick >= self.t, (self.line.name, tick, self.t)
        self.t = tick
        return self

    def to(self, x, z, yaw, pitch=0.0):
        """There at once: while nobody is looking."""
        self.x, self.z, self.yaw, self.pitch = x, z, yaw, pitch
        return self.put()

    def walk(self, x, z, speed=0.13):
        x0, z0 = self.x, self.z
        n = max(1, round(math.hypot(x - x0, z - z0) / speed))
        self.yaw, self.pitch = yaw_to(x0, z0, x, z), 0.0
        for i in range(1, n + 1):
            self.x, self.z = x0 + (x - x0) * i / n, z0 + (z - z0) * i / n
            self.t += 1
            self.put()
            if i % 7 == 1:
                self.sound("block.wool.step", 0.5, 1.4)
        return self

    def turn(self, yaw, ticks=4, pitch=None):
        a, b = self.yaw, self.yaw + (yaw - self.yaw + 180) % 360 - 180
        p, q = self.pitch, self.pitch if pitch is None else pitch
        for i in range(1, ticks + 1):
            self.yaw, self.pitch = a + (b - a) * i / ticks, p + (q - p) * i / ticks
            self.t += 1
            self.put()
        return self

    def nod(self, pitch, ticks=3):
        return self.turn(self.yaw, ticks, pitch)

    def sit(self, yes=True):
        self.line.on(self.t, "data modify entity %s Sitting set value %db" % (CAT, yes))
        return self

    def sound(self, name, volume=1.0, pitch=1.0):
        self.line.on(self.t, at_her(name, volume, pitch))
        return self

    def sniff(self, times=2, down=38):
        """Nose down to it, a sniff or two, each a small dip of the head."""
        self.nod(down, 4)
        for _ in range(times):
            self.sound("entity.fox.sniff", 1.0, 1.35)
            self.nod(down + 10, 2).nod(down, 3).wait(3)
        return self

    def shove(self, reach=0.13):
        """The whole cat leans into it and comes back."""
        z = self.z
        for d in (0.7, 1.0, 0.8, 0.4, 0.0):
            self.z = z + reach * d
            self.t += 1
            self.put()
        self.z = z
        return self


# --- the table, laid again --------------------------------------------------------------------

LIGHTS = [(x, 87, MID) for x in (115, 123, 130)] + [(137, 88, MID)]
# what stands where she walks, where a dish goes over, or before the camera
IN_THE_WAY = [(114, 240), (120, 239), (124, 239), (130, 239), (131, 239), (129, 240), (130, 240), (121, 241), (123, 241), (126, 241), (128, 241), (131, 241)]
CANDLES = {(115, 241): 2, (127, 240): 3, (129, 241): 2, (115, 239): 4, (114, 239): 1}


def cell(x, y, z):
    return " ".join("~%d" % d if d else "~" for d in (x - BASE[0], y - BASE[1], z - BASE[2]))


def lay(x, y, z, block):
    return placed("setblock %s minecraft:%s" % (cell(x, y, z), block))


def laid():
    write(f("laid"), ["# The long table, whole again, and lit."] + [lay(x, WALK, MID + 1, "white_wool") for x in range(PLACES[0], PLACES[1] + 1)]
          + [lay(x, TOP, z, "air") for x, z in IN_THE_WAY] + [lay(120, y, MID, "air") for y in range(TOP + 2, 92)] + [call("lamps_up")])
    write(f("lamps_up"), [lay(x, y, z, "light[level=15,waterlogged=false]") for x, y, z in LIGHTS]
          + [lay(x, TOP, z, "white_candle[candles=%d,lit=true,waterlogged=false]" % n) for (x, z), n in CANDLES.items()])
    write(f("lamps_out"), [lay(x, y, z, "air") for x, y, z in LIGHTS]
          + [lay(x, TOP, z, "white_candle[candles=%d,lit=false,waterlogged=false]" % n) for (x, z), n in CANDLES.items()])
    write(f("chair"), ["# The party's own chair, pulled up to the table."] + [
        lay(114, WALK, 237, "air"), lay(114, WALK, 238, "dark_oak_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]")])
    write(f("wave"), ["# What it wears breaks over everybody."] + [
        "execute as @a at @s run particle minecraft:splash ~ ~1.2 ~ 1.6 1.2 1.6 0.2 260 force",
        heard("entity.generic.splash", 1.0, 0.5), heard("ambient.underwater.enter", 1.0, 0.6)])


# --- the timelines ------------------------------------------------------------------------------

FIRST = {"dark": 1, "lid": 1, "collar": 6, "mouth": 2, "into": 3, "held": 2}


EYE = (118, 85, 240)  # the cell the first shot of the table is seen from


def lid():
    """A black cube round that eye, turned inside out: from within it is dark, while the square beyond it is being drawn."""
    assert EYE == tuple(BASE)  # a body is made at the mark itself
    tag, half = S + "_kelda_lid", 0.3
    write(f("lid_on"), ["kill @e[type=minecraft:block_display,tag=%s]" % tag, placed(
        'summon minecraft:block_display ~ ~ ~ {Tags:["%s","%s"],block_state:{Name:"minecraft:black_concrete"},brightness:{sky:0,block:0},'
        'transformation:{translation:[%gf,%gf,%gf],left_rotation:[0f,0f,0f,1f],scale:[%gf,%gf,%gf],right_rotation:[0f,0f,0f,1f]}}'
        % (S, tag, half, half + 0.5, half, *(-2 * half,) * 3))])
    write(f("lid_off"), ["kill @e[type=minecraft:block_display,tag=%s]" % tag])


def first():
    """The table again: Maren sees to your collar, and the Guest opens its mouth."""
    a, end = starts(FIRST.values())
    t = Timeline(f("first"), end)
    t.on(a[2], call("lid_off"))
    t.on(0, "function " + own("seated"), "function " + own("faces/smiling"), *sc.all_look(*sc.HEADS))
    t.on(2, placed("tp %s %s 0 26" % (MAREN, at(sc.MAREN_AT[0], WALK, sc.MAREN_AT[1]))))
    collar = a[2]
    for k, tug in enumerate((30, 48, 66)):
        for i, d in enumerate((0.06, 0.14, 0.18, 0.10, 0.04, 0.0)):
            t.on(collar + tug + i, placed("tp %s %s 0 30" % (MAREN, at(sc.MAREN_AT[0], WALK, sc.MAREN_AT[1] + d))))
        t.on(collar + tug, "execute at %s run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.2" % MAREN)
    t.on(a[3] - 6, *sc.all_look(136, 92, 240.5))
    t.save()


def beside():
    """In your own eyes: a thump, and she is there."""
    t = Timeline(f("beside"), 64)
    x, y, z = BESIDE
    near = yaw_to(x, z, HELD[0], HELD[2])
    t.on(0, turn_party(x, y + 0.45, z), *sc.all_look(*HELD))
    t.on(4, turn_party(x, y + 0.45, z))
    write(f("cat_in"), summoned(x, y + 1.3, 243.0, 180, 0))
    t.on(14, call("cat_in"))
    for i in range(1, 6):
        t.on(14 + i, placed("tp %s %s %.1f 0" % (CAT, at(x, y + 1.3 * (1 - (i / 5) ** 2), 243.0 + (z - 243.0) * i / 5), near - 28 if i == 5 else 180)))
    t.on(19, at_her("block.wool.fall", 2, 0.8), at_her("block.wool.step", 2, 0.6), "function " + own(f("staring")), *sc.all_look(x, y + 0.4, z))
    t.on(38, "data modify entity %s Sitting set value 1b" % CAT)
    t.on(42, call("click_in"), score("clicks", 0), score("rest", 0), score("purr", 0), score("left", PATIENCE), score("listens", 1), call("listen"))
    t.save()
    # a box on her for the first of the party; for each of the others, whose way to her is past a friend's head, one on that
    # way and short of the head
    write(f("click_in"), box(x, y, z, 0.9) + [line for i in (1, 2, 3) for line in box(HELD[0] - i + 0.5, TOP, MID + 0.62, 0.4, i)])
    hers = "@e[type=minecraft:interaction,tag=%s_kelda-box]" % S
    write(f("listen"), [
        "# Whoever touches her, the party has: once in a while, not once a tick.",
        "execute unless score kelda-listens %s matches 1 run return 0" % S,
        "scoreboard players remove kelda-rest %s 1" % S, "scoreboard players remove kelda-purr %s 1" % S, "scoreboard players remove kelda-left %s 1" % S,
        "execute if score kelda-purr %s matches ..0 run %s" % (S, at_her("entity.cat.purr", 0.8, 0.9)),
        "execute if score kelda-purr %s matches ..0 run %s" % (S, score("purr", 46)),
        "execute if score kelda-left %s matches ..0 run %s" % (S, call("clicked")),
        *["execute as %s if data entity @s %s run %s" % (hers, act, call("clicked")) for act in ("interaction", "attack")],
        *["execute as %s run data remove entity @s %s" % (hers, act) for act in ("interaction", "attack")],
        "schedule %s 1t" % call("listen")])
    write(f("clicked"), ["execute if score kelda-rest %s matches 1.. run return 0" % S, score("rest", 30), score("left", PATIENCE),
                         "scoreboard players add kelda-clicks %s 1" % S])
    write(f("deaf"), ["# There is no touching her now.", score("listens", 0), "kill " + hers])


def box(x, y, z, wide, k=0):
    tag = "kelda-box%d" % k
    lines = sc.made(tag, "interaction", x, y, z, 0, "width:%sf,height:1.0f,response:1b," % wide)
    return [lines[0].replace('Tags:["%s",' % S, 'Tags:["%s","%s_kelda-box",' % (S, S)), lines[1]]


def x_y_z(x, up, z):
    return x, TOP + up, z


def smell():
    """She leans over and sniffs you."""
    t = Timeline(f("smell"), 70)
    t.on(0, call("deaf"))
    near = yaw_to(BESIDE[0], BESIDE[2], HELD[0], HELD[2])
    c = Cat(t, BESIDE[0], BESIDE[2], near).sit(False).wait(2)
    c.walk(HELD[0] + 0.85, MID + 0.62, 0.05)
    # the party looks up at her as she bends to them, and back when she is done
    low, high = (x_y_z(BESIDE[0], 0.45, BESIDE[2]), x_y_z(HELD[0] + 0.85, 0.72, MID + 0.62))
    look = lambda a, b, t0, n=6: [t.on(t0 + i, turn_party(*(p + (q - p) * i / n for p, q in zip(a, b)))) for i in range(1, n + 1)]
    look(low, high, 3)
    c.sniff(3, 10)
    look(high, low, c.t)
    c.walk(BESIDE[0] - 0.15, BESIDE[2], 0.07).turn(near - 28).sit()
    t.save()


SECOND = {"chicken": 8, "stew": 5, "cakes": 4, "rows": 2, "head": 4, "cat": 4, "guest": 5, "again": 6, "maren": 4, "answer": 8, "paw": 7, "dark": 3}
AT, SECOND_ENDS = starts(SECOND.values())
AT = dict(zip(SECOND, AT))
PUSH, CRASH = {}, {}  # dish: the tick she starts on it, the tick its plate breaks
BLOW = AT["paw"] + 24  # the tick the paw starts down


def second(lengths):
    """She inspects the dinner. `lengths`: each dish's push, in ticks."""
    t = Timeline(f("second"), SECOND_ENDS + 5)
    x = {n: c + 0.5 for n, c in DISHES.items()}
    t.on(0, placed("tp %s %s -30 0" % (MAREN, at(SHAKES[0], WALK, SHAKES[1]))))
    c = Cat(t, x["chicken"] - 1.9, LANE, -90).sit(False).put()

    def fall(name):
        """The guests follow it down with their eyes, and come back up to her."""
        CRASH[name] = PUSH[name] + lengths[name]
        t.on(CRASH[name], *sc.all_look(x[name], WALK, 242.9))
        t.on(CRASH[name] + 22, *sc.all_look(x[name], TOP + 0.3, LANE))

    # the chicken: all of it, slowly
    c.walk(x["chicken"], LANE).turn(0, 5).wait(3).sniff(2).wait(3).nod(-4, 4).wait(16)
    PUSH["chicken"] = c.t
    for tap in (0, 13, 26):
        c.until(PUSH["chicken"] + tap).shove()
    fall("chicken")
    c.until(PUSH["chicken"] + 38).nod(42, 6).until(CRASH["chicken"] + 6).nod(-6, 4)
    # the stew: less
    c.until(AT["stew"]).to(x["stew"] - 1.9, LANE, -90).walk(x["stew"], LANE, 0.15).turn(0, 4).sniff(1).nod(-4, 3).wait(6)
    PUSH["stew"] = c.t
    c.shove().until(PUSH["stew"] + 10).shove()
    fall("stew")
    c.until(PUSH["stew"] + 18).nod(42, 4).until(CRASH["stew"] + 6).nod(-6, 4)
    # the cakes: one look
    c.until(AT["cakes"]).to(x["cakes"] - 1.9, LANE, -90).walk(x["cakes"], LANE, 0.15).turn(0, 3).sniff(1, 30)
    PUSH["cakes"] = c.t
    c.shove(0.2)
    fall("cakes")
    c.until(CRASH["cakes"] + 14)
    # to the head of the table, everyone's eyes on her
    c.until(AT["rows"]).walk(HEAD[0] - 0.5, HEAD[1], 0.07)
    t.on(AT["rows"] + 1, *sc.all_look(131, TOP + 0.4, 240.5), "rotate %s 0 20" % MAREN)
    c.until(max(c.t, AT["head"])).turn(-90, 3).sit()
    c.until(AT["head"] + 14).nod(-38, 8).wait(8)
    for _ in range(2):
        c.sound("entity.fox.sniff", 1.0, 1.2).nod(-46, 2).nod(-38, 3).wait(6)
    # to the great thing over her, and so nearly to the camera, whose eye is as high as hers
    c.until(AT["cat"]).to(131.5, 240.66, -76, 2)
    c.until(AT["guest"]).to(HEAD[0] - 0.5, HEAD[1], -90, -38)
    # Maren, and the answer over the shoulder
    c.until(AT["maren"]).nod(0, 3)
    t.on(AT["maren"], "rotate %s 0 22" % MAREN)
    for i in range(0, 76, 2):  # she shakes
        t.on(AT["maren"] + i, placed("tp %s %s -20 10" % (MAREN, at(SHAKES[0] + (0.02 if i % 4 else -0.02), WALK, SHAKES[1]))))
    to_maren = yaw_to(131.42, 240.36, *SHAKES) + 16  # Maren, by whose shoulder the camera stands
    c.until(AT["answer"]).to(131.42, 240.36, -90, -20).wait(8).turn(to_maren, 6, 12)
    c.until(AT["answer"] + 146).turn(-90, 7, -14)
    t.on(AT["paw"] + 14, *sc.all_look(138, 110, 240.5), "rotate %s -90 -50" % MAREN)
    t.on(BLOW + lengths["paw"] + 2, "function " + own("faces/smiling"))
    t.on(AT["dark"], call("off_the_table"))
    c.until(AT["dark"] + 5).to(*BY_IT, 72, -14)
    t.save()


BY_IT = (126.05, 241.28)  # beside the main course, clear of the lemon in its mouth


def third():
    """Lamps up: the main course, and the cat beside it."""
    t = Timeline(f("third"), 190)
    c = Cat(t, *BY_IT, 72)
    c.until(108).turn(-36, 7, -4)  # over her shoulder, to the party
    c.until(176).turn(110, 6, 4)
    t.save()
    write(f("off_the_table"), ["# Nobody who sat there stayed for the main course.", "function " + own("strike")] + summoned(BY_IT[0], TOP, BY_IT[1], 72, 1))


def morning():
    """The table by daylight: nobody at it but the party and the cat."""
    x, y, z = CHAIR
    t = Timeline(f("morning"), 240)
    t.on(0, "function " + own("strike"), call("chair"), call("cat_home"), "function " + own("free"), call("lamps_out"))
    t.save()
    write(f("cat_home"), summoned(x, y, z, 34, 1))
    write(f("last_click"), box(x, y, z, 0.9) + [score("clicks", 100), score("rest", 0), score("purr", 0), score("left", 3 * PATIENCE // 2),
                                                 score("listens", 1), call("listen"), turn_party(x, y + 0.45, z)])
    write(f("eaten"), ["# That is all of it.", score("over", 1), call("deaf")])


def offers(t0):
    """She leans on the last piece, three times, from `t0` of the shot it is seen in."""
    t = Timeline(f("offers"), t0 + 60)
    c = Cat(t, CHAIR[0], CHAIR[2], 34, CHAIR[1])
    c.until(t0 - 8).turn(4, 5, 18)
    for tap in (0, 12, 24):
        c.until(t0 + tap).shove(0.16)
    c.until(t0 + 40).turn(48, 6, -4)
    t.save()


def save():
    """Everything above, as files. Answers how long each push and the paw's fall are."""
    from faces import TABLE
    lengths = rigs.write()
    lengths = {"paw": lengths[0], **lengths[1]}
    write(f("setup"), ["scoreboard objectives add %s dummy" % S] + [score(n, 0) for n in ("clicks", "rest", "purr", "listens", "over", "phase")])
    for n in (3, 4, 5):
        write(f("phase_%d" % n), [score("phase", n)])
    write(f("here"), ["scoreboard objectives add %s dummy" % S, score("phase", 1)])
    write(f("staring"), ["# Nobody at the table has seen this before."] + [sc.wear(w, "staring") for w in TABLE])
    laid(), lid(), first(), beside(), smell(), second(lengths), third(), morning(), offers(20)
    coat.write()
    return lengths
