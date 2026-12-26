"""The loose bodies of the scene and what each does, tick by tick, written as the
campaign's own functions.

The cat, Maren and the guests at the table are bodies the content makes and tags
(`mcs…`), so the content may walk, turn and seat them. A `Timeline` is one
function run every tick: a clock, and a line for each thing that happens on it.
Everything is placed from one mark, the middle of the table's top.
"""
import math, os
from place import *

S = "mcs"  # the scene's own objective


def at(x, y, z):
    dx, dy, dz = base_offset(x, y, z)
    return " ".join("~" + (f"{round(v, 3):g}" if round(v, 3) else "") for v in (dx, dy, dz))


def placed(line):
    return "execute positioned {{pos:anchor/base}} run " + line


def one(tag):
    kind = {"cat": "cat", "click": "interaction"}.get(tag, "item_display" if tag.startswith("seat_") else "mannequin")
    return f"@e[type=minecraft:{kind},tag={S}_{tag},limit=1]"


def write(name, lines):
    d = os.path.join(CAMPAIGN, "content", "function")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, name + ".mcfunction"), "w") as f:
        f.write("\n".join(lines) + "\n")


# who sits where, and which way they look when they look at the table's middle
SIT = {"bernt": (115, NORTH), "elin": (123, NORTH), "kettil": (127, NORTH), "magnhild": (115, SOUTH),
       "oskar": (119, SOUTH), "runa": (123, SOUTH), "vidar": (127, SOUTH), "inga": (131, SOUTH)}
MODEL = {"agathe": "slim", "bernt": "wide", "elin": "slim", "inga": "slim", "kettil": "wide", "magnhild": "slim",
         "oskar": "wide", "runa": "slim", "vidar": "wide"}


def texture(who, face):
    return '{texture:"delvewright:npc/%s/%s-%s",model:"%s"}' % (NAME, who, face, MODEL[who])


def made(tag, x, y, z, yaw, line):
    """A body is made at a whole offset of the mark, then put exactly in place."""
    return [placed(line % "~ ~ ~"), placed(f"tp {one(tag)} {at(x, y, z)} {yaw} 0")]


def mannequin(who, x, y, z, yaw, pose="standing"):
    return made(who, x, y, z, yaw, 'summon minecraft:mannequin %%s {profile:%s,immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,'
                  'hide_description:1b,pose:"%s",Tags:["%s","%s_%s"]}' % (texture(who, "smiling"), pose, S, S, who))


def seat_z(z):
    return z + (0.72 if z == NORTH else 0.28)


def yaw_to(x0, z0, x1, z1):
    return math.degrees(math.atan2(-(x1 - x0), z1 - z0))


def look(who, x, y, z):
    """Turn one of the seated to a point: `rotate`, by the numbers."""
    sx, sz = SIT[who]
    px, py, pz = sx + 0.5, WALK + 1.35, seat_z(sz)
    d = math.hypot(x - px, z - pz)
    return "rotate %s %.1f %.1f" % (one(who), yaw_to(px, pz, x, z), math.degrees(math.atan2(py - y, d)))


def all_look(x, y, z, skip=()):
    return [look(w, x, y, z) for w in SIT if w not in skip]


def faces(face):
    return [f"data modify entity {one(w)} profile set value {texture(w, face)}" for w in MODEL]


class Timeline:
    def __init__(self, name, length):
        self.name, self.length, self.rows, self.free = name, length, {}, []

    def on(self, tick, *lines):
        self.rows.setdefault(int(tick), []).extend(lines)
        return self

    def save(self):
        clock, own = f"{self.name}_t {S}", "{{own:%s_tick}}" % self.name
        write(self.name, [f"# {self.name}: from its first tick.", f"scoreboard players set {clock} -1",
                          f"function {own}"])
        out = [f"# {self.name}: one tick of it. Written by design/generator/stagecraft.py.",
               f"scoreboard players add {clock} 1"]
        for t in sorted(self.rows):
            out += [f"execute if score {clock} matches {t} run {line}" for line in self.rows[t]]
        out += self.free
        out.append(f"execute if score {clock} matches ..{self.length} run schedule function {own} 1t")
        write(self.name + "_tick", out)


class Cat:
    """The cat on a timeline: where she is, which way she faces, her head's tilt."""

    def __init__(self, line, x, z, yaw, y=float(TOP)):
        self.line, self.x, self.y, self.z, self.yaw, self.pitch, self.t = line, x, y, z, yaw, 0.0, 0

    def put(self, t=None):
        self.line.on(self.t if t is None else t,
                     placed("tp %s %s %.1f %.1f" % (one("cat"), at(self.x, self.y, self.z), self.yaw, self.pitch)))

    def wait(self, ticks):
        self.t += ticks
        return self

    def until(self, tick):
        assert tick >= self.t, (tick, self.t)
        self.t = tick
        return self

    def walk(self, x, z, speed=0.13):
        d = math.hypot(x - self.x, z - self.z)
        n = max(1, round(d / speed))
        x0, z0 = self.x, self.z
        self.yaw, self.pitch = yaw_to(x0, z0, x, z), 0.0
        for i in range(1, n + 1):
            self.x, self.z = x0 + (x - x0) * i / n, z0 + (z - z0) * i / n
            self.t += 1
            self.put()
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
        self.line.on(self.t, f"data modify entity {one('cat')} Sitting set value {int(yes)}b")
        return self

    def sound(self, name, volume=1.0, pitch=1.0):
        self.line.on(self.t, f"execute at {one('cat')} run playsound minecraft:{name} neutral @a ~ ~ ~ {volume} {pitch}")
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


def summon_cat(x, y, z, yaw, sitting):
    return made("cat", x, y, z, yaw, 'summon minecraft:cat %%s {variant:"minecraft:british_shorthair",NoAI:1b,Silent:1b,'
                'Invulnerable:1b,NoGravity:1b,PersistenceRequired:1b,Sitting:%db,Tags:["%s","%s_cat"]}' % (sitting, S, S))


def click_box(x, y, z):
    return made("click", x, y, z, 0, 'summon minecraft:interaction %%s {width:1.1f,height:1.0f,response:1b,'
                'Tags:["%s","%s_click"]}' % (S, S))


FACE = "execute as @a at @s run rotate @s facing {{pos:anchor/%s}}"


def dress():
    """The table filled again."""
    out = ["# The table filled again: chairs, guests, Maren.", f"scoreboard objectives add {S} dummy",
           "function {{own:strike}}"]
    for w, (x, z) in SIT.items():
        yaw = 0 if z == NORTH else 180
        out += made("seat_" + w, x + 0.5, WALK + 0.48, seat_z(z), 0,
                    'summon minecraft:item_display %%s {Tags:["%s","%s_seat_%s"]}' % (S, S, w))
        out += mannequin(w, x + 0.5, WALK + 0.48, seat_z(z), yaw)
        out.append(f"ride {one(w)} mount {one('seat_' + w)}")
    out += mannequin("agathe", TRENCH[1] + 0.5, WALK, 238.55, 0)
    out += all_look(TRENCH[1] + 0.5, TOP + 0.2, MID + 0.5)
    write("dress", out)
    write("strike", ["# Every loose body of the scene gone.", f"kill @e[type=!minecraft:player,tag={S}]"])


HELD = (TRENCH[1] + 0.5, TOP + 0.12, MID + 0.5)   # the first of the party: its eyes


def first():
    """The table again: Maren sees to your collar, and the Guest opens its mouth."""
    t = Timeline("first", 330)
    t.on(0, "function {{own:dress}}", FACE % "guest")
    maren = one("agathe")

    def lean(tick, z, pitch):
        t.on(tick, placed(f"tp {maren} {at(TRENCH[1] + 0.5, WALK, z)} 0 {pitch}"))

    m = 103  # the third shot
    t.on(m - 4, f'data modify entity {maren} pose set value "crouching"')
    for k, tug in enumerate((8, 24, 38)):
        for i, d in enumerate((0.05, 0.12, 0.16, 0.10, 0.04, 0.0)):
            lean(m + tug + i, 238.62 + d, 24)
        t.on(m + tug, f"execute at {maren} run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 {1.3 - 0.1 * k}")
    t.on(m + 52, f'data modify entity {maren} pose set value "standing"')
    lean(m + 53, 238.4, 0)
    # everyone looks up at the Guest
    t.on(168, *all_look(134, 92, 240.5), f"rotate {maren} facing {{{{pos:anchor/guest}}}}")
    t.save()


def beside():
    """In your own eyes: a thump, and she is there."""
    t = Timeline("beside", 60)
    x, z = TRENCH[1] + 0.5, MID + 1.5
    t.on(0, FACE % "cat-sits", *all_look(*HELD), *faces("staring"))
    n = 5
    write("cat_in", summon_cat(x, TOP + 1.3, 242.6, 180, 0))
    write("click_in", click_box(x, TOP, z))
    t.on(14, "function {{own:cat_in}}")
    for i in range(1, n + 1):
        t.on(14 + i, placed("tp %s %s 180 0" % (one("cat"), at(x, TOP + 1.3 * (1 - (i / n) ** 2), 242.6 + (z - 242.6) * i / n))))
    t.on(14 + n, f"execute at {one('cat')} run playsound minecraft:block.wool.fall neutral @a ~ ~ ~ 2 0.8",
         f"execute at {one('cat')} run playsound minecraft:block.wool.step neutral @a ~ ~ ~ 2 0.6")
    t.on(34, f"data modify entity {one('cat')} Sitting set value 1b")
    t.on(36, "function {{own:click_in}}",
         f"scoreboard players set clicks {S} 0", f"scoreboard players set rest {S} 0", f"scoreboard players set purr {S} 0",
         "function {{own:listen}}")
    t.save()
    # she can be clicked, and nothing else can
    write("listen", [
        "# Whoever clicks the cat, the party has clicked her: once in a while, not once a tick.",
        f"scoreboard players remove rest {S} 1", f"scoreboard players remove purr {S} 1",
        f"execute if score clicks {S} matches ..1 if score purr {S} matches ..0 at {one('cat')} run "
        "playsound minecraft:entity.cat.purr neutral @a ~ ~ ~ 0.8 0.9",
        f"execute if score purr {S} matches ..0 run scoreboard players set purr {S} 46",
        f"execute as @e[type=minecraft:interaction,tag={S}_click] if data entity @s interaction run function {{{{own:clicked}}}}",
        f"execute as @e[type=minecraft:interaction,tag={S}_click] if data entity @s attack run function {{{{own:clicked}}}}",
        f"execute if entity @e[type=minecraft:interaction,tag={S}_click] run schedule function {{{{own:listen}}}} 1t"])
    write("clicked", [f"data remove entity {one('click')} interaction", f"data remove entity {one('click')} attack",
                      f"execute if score rest {S} matches ..0 run scoreboard players add clicks {S} 1",
                      f"execute if score rest {S} matches ..0 run scoreboard players set rest {S} 30"])


def smell():
    """She leans over and sniffs you."""
    t = Timeline("smell", 70)
    t.on(0, f"kill @e[type=minecraft:interaction,tag={S}_click]", f"data modify entity {one('cat')} Sitting set value 0b")
    c = Cat(t, TRENCH[1] + 0.5, MID + 1.5, 180)
    c.t = 2
    c.walk(TRENCH[1] + 0.5, MID + 1.22, 0.07).sniff(3, 14)
    c.walk(TRENCH[1] + 0.5, MID + 1.32, 0.07)
    c.yaw = 180.0
    c.put()
    c.sit()
    t.save()


def shots(seconds):
    """The tick each shot starts on: a cut costs one tick."""
    out, t = [], 0
    for s in seconds:
        out.append(t)
        t += 20 * s + 1
    return out, t


SECOND = {"chicken": 8, "turnips": 5, "cakes": 4, "rows": 2, "head": 4, "cat": 3, "guest": 4, "again": 7,
          "maren": 3, "answer": 6, "paw": 4, "dark": 3}
AT, SECOND_ENDS = shots(SECOND.values())
AT = dict(zip(SECOND, AT))
CRASH = {}  # dish: the tick its plate breaks
PUSH = {}
LANE = 240.02


def second(lengths):
    """She inspects the dinner. `lengths` is each dish's push, in ticks."""
    t = Timeline("second", SECOND_ENDS + 5)
    t.on(0, f"data modify entity {one('cat')} Sitting set value 0b",
         placed(f"tp {one('agathe')} {at(131.3, WALK, 238.3)} 0 0"))
    x = {n: c + 0.5 for n, c in DISHES.items()}
    c = Cat(t, x["chicken"] - 2.6, LANE, -90)
    c.put(0)

    def fall(name):
        """The guests follow it down with their eyes, and come back up to her."""
        t.on(CRASH[name], *all_look(x[name], WALK, 242.9))
        t.on(CRASH[name] + 22, *all_look(x[name], TOP + 0.3, LANE))

    # the chicken: all of it, slowly
    c.walk(x["chicken"], LANE).turn(0, 5).wait(3).sniff(2).wait(3).nod(-4, 4).wait(16)
    PUSH["chicken"] = c.t
    for k, tap in enumerate((0, 13, 26)):
        c.until(PUSH["chicken"] + tap).shove()
    CRASH["chicken"] = PUSH["chicken"] + lengths["chicken"]
    c.until(PUSH["chicken"] + 38).nod(42, 6).until(CRASH["chicken"] + 6).nod(-6, 4)
    fall("chicken")
    # the turnips: less
    c.until(AT["turnips"]).walk(x["turnips"] - 1.9, LANE, 1.0)
    c.walk(x["turnips"], LANE, 0.15).turn(0, 4).sniff(1).nod(-4, 3).wait(6)
    PUSH["turnips"] = c.t
    c.shove().until(PUSH["turnips"] + 10).shove()
    CRASH["turnips"] = PUSH["turnips"] + lengths["turnips"]
    c.until(PUSH["turnips"] + 18).nod(42, 4).until(CRASH["turnips"] + 6).nod(-6, 4)
    fall("turnips")
    # the cakes: one look
    c.until(AT["cakes"]).walk(x["cakes"] - 1.9, LANE, 1.0)
    c.walk(x["cakes"], LANE, 0.15).turn(0, 3).sniff(1, 30)
    PUSH["cakes"] = c.t
    c.shove(0.2)
    CRASH["cakes"] = PUSH["cakes"] + lengths["cakes"]
    fall("cakes")
    c.until(CRASH["cakes"] + 14)
    # to the head of the table, everyone's eyes on her
    c.until(AT["rows"]).walk(131.2, 240.5, 0.06)
    t.on(AT["rows"] + 1, *all_look(131, TOP + 0.4, 240.5), f"rotate {one('agathe')} 0 20")
    c.until(max(c.t, AT["head"])).turn(-90, 3).sit()
    c.until(AT["head"] + 14).nod(-38, 8).wait(8)
    for _ in range(2):
        c.sound("entity.fox.sniff", 1.0, 1.2).nod(-46, 2).nod(-38, 3).wait(6)
    c.until(AT["cat"]).turn(-90, 1, 0)
    c.until(AT["guest"]).nod(-38, 2)
    # Maren, and the answer over the shoulder
    c.until(AT["maren"]).nod(0, 3)
    t.on(AT["maren"], f"rotate {one('agathe')} 0 22")
    for i in range(0, 56, 2):  # she shakes
        t.on(AT["maren"] + i, placed(f"tp {one('agathe')} {at(131.3 + (0.02 if i % 4 else -0.02), WALK, 238.3)} 0 20"))
    c.until(AT["answer"] + 6).turn(-165, 6, -6)
    c.until(AT["answer"] + 50).turn(-90, 6, 0)
    t.on(AT["paw"] + 24, *all_look(138, 110, 240.5), f"rotate {one('agathe')} -90 -50")
    t.on(AT["dark"], placed(f"tp {one('cat')} {at(124.6, TOP, 240.5)} 90 0"))
    t.save()


def third():
    """Lamps up: the main course, and the cat beside it."""
    t = Timeline("third", 175)
    t.on(0, *all_look(118, TOP + 1.5, 240.5), f"rotate {one('agathe')} 90 0",
         placed(f"tp {one('agathe')} {at(131.3, WALK, 238.3)} 90 -5"))
    t.on(60, f"rotate {one('cat')} 90 -20")
    t.on(100, f"rotate {one('cat')} 90 6")
    t.save()


def morning():
    """The table by daylight: nobody at it but the party and the cat."""
    t = Timeline("morning", 200)
    t.on(0, "function {{own:strike}}", "function {{own:cat_home}}",
         FACE % "breakfast")
    t.save()
    write("cat_home", summon_cat(114.5, WALK + 0.95, 238.6, 0, 1))
    write("last_click", click_box(114.5, WALK + 0.9, 238.6) + [
        f"scoreboard players set clicks {S} 100", f"scoreboard players set rest {S} 0", f"scoreboard players set purr {S} 0",
        "function {{own:listen}}"])


def save(lengths):
    write("setup", [f"scoreboard objectives add {S} dummy"])
    dress()
    first()
    beside()
    smell()
    second(lengths)
    third()
    morning()
