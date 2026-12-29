"""What each bad ending shows: its shots, its words, and the bodies in them.

The first showing is whole; after that a short one, for a party that has come back for something else. Bodies are this
campaign's own (`content/function/day/`, tag `ht_end`), made at the set's own mark once the camera has loaded it, and gone
when the camera is."""
import json, os, shutil
import angler
import stagecraft as sc
import table
import tells
import town
from acts import *
from dsl import *
from marks import MARKS

SPOT = {name: cell for stations in MARKS.values() for name, (cell, _, _) in stations.items() if cell}
with open(os.path.join(os.path.dirname(CAMPAIGN), "foot-of-the-mountain", "skins", "cast.json")) as _f:
    MODELS = {s["texture_id"]: s["model"] for s in json.load(_f)["skins"]}
NEWCOMERS = ("runa", "kettil", "fenna", "sverre")  # the guests of another year: nobody the party has met
OWN = "ht_end"
WHO = "@e[type=minecraft:%s,tag=ht_end_%s,limit=1]"


def said(text):
    return say(text, "subtitle")


def mark(anchor, x, y, z):
    """A cell of the world, from a mark."""
    return {"anchor": "anchor/" + anchor, "offset": [a - b for a, b in zip((x, y, z), SPOT[anchor])]}


def shot(anchor, seconds, path, look):
    return {"seconds": seconds, "path": [mark(anchor, *p) for p in path], "look_at": mark(anchor, *look), "subject": "landscape"}


def from_mark(anchor, line, x, y, z):
    """A command at a point of the world, from a mark: `{at}` in the line is the point."""
    d = (x - SPOT[anchor][0] - 0.5, y - SPOT[anchor][1], z - SPOT[anchor][2] - 0.5)
    return "execute positioned {{pos:anchor/%s}} run %s" % (anchor, line.replace("{at}", " ".join("~%g" % round(v, 3) if round(v, 3) else "~" for v in d)))


def skin(who):
    return 'profile:{texture:"delvewright:npc/%s/%s",model:"%s"},' % (NAME, who, MODELS[who])


def cast(t, first, rows):
    """`(tag, who, anchor, x, y, z, yaw)`. Each is made once, as soon as there is ground loaded to make it on: a set far out
    at sea is loaded by the camera that comes to look at it."""
    for tag, who, anchor, x, y, z, yaw in rows:
        sc.write("end/make_" + tag, [from_mark(anchor, 'summon minecraft:mannequin ~ ~ ~ {%simmovable:1b,'
                                     'Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,Tags:["%s","%s_%s"]}' % (skin(who), OWN, OWN, tag), x, y, z),
                                     from_mark(anchor, "tp %s {at} %g 0" % (WHO % ("mannequin", tag), yaw), x, y, z)])
        for k in range(first, first + 24, 3):
            t.on(k, "execute unless entity %s run function %s" % (WHO % ("mannequin", tag), sc.own("end/make_" + tag)))


def gone(t, tick):
    t.on(tick, "function " + sc.own("end/gone"))


def tune(t, start, stop, volume=0.8):
    for bar in range(start, stop, 96):
        for at_, n in sc.JIG:
            if bar + at_ < stop:
                t.on(bar + at_, sc.note("flute", n, volume))
                if at_ % 12 == 0:
                    t.on(bar + at_, sc.note("bass", (n - 8) % 12, 0.6))


# --- Slipping Away ---------------------------------------------------------------------------

DAWN = {"whole": (8, 6), "short": (5,)}
SINGERS = [("runa", 124.6, 63, 631.5), ("kettil", 124.7, 63, 634.5), ("fenna", 124.6, 63, 637.0), ("sverre", 126.8, 63, 632.8)]


def slipping_away(which, then):
    secs = DAWN[which]
    a, end = starts(secs)
    t = sc.Timeline("dawn_" + which, end)
    cast(t, 1, [("singer_%d" % k, who, "dawn-other", x, y, z, 90) for k, (who, x, y, z) in enumerate(SINGERS)])
    tune(t, 6, end - 10)
    for k, (who, x, y, z) in enumerate(SINGERS):  # they wave with all of themselves
        for i in range(30, end - 2, 2):
            hop = max(0.0, [0.0, 0.25, 0.38, 0.3, 0.1, 0.0, 0.0, 0.0][(i // 2 + 3 * k) % 8])
            t.on(i, from_mark("dawn-other", "tp %s {at} %d 0" % (WHO % ("mannequin", "singer_%d" % k), 90 + (14 if (i // 8 + k) % 2 else -14)), x, y + hop, z))
        for i in range(34 + 9 * k, end - 2, 36):
            t.on(i, "execute at %s run particle minecraft:note ~ ~2.3 ~ 0.3 0.1 0.3 1 2" % (WHO % ("mannequin", "singer_%d" % k)))
    gone(t, end)
    t.save()
    shots = [shot("dawn-boat", secs[0], [(115, 66, 645), (115, 66, 638)], (126, 65, 634))]
    words = [(20, [said("At dawn, another boat.")])]
    if which == "whole":
        shots.append(shot("dawn-boat", secs[1], [(115, 65, 637), (116, 65, 636)], (125, 64, 633)))
        words += [(62, [said("Everybody on it is singing.")]), (104, [said("Last night's dinner was spoiled.")]), (136, [said("They have sent for new guests.")]),
                  (a[1] + 8, [said("You wave at them to turn back.")]), (a[1] + 62, [said("They wave back, delighted.")])]
    words += [(end - 34, card("Slipping Away"))]
    return [*town.dawn(), {"type": "cutscene", "party": "absent", "shots": shots, "then": then}, run("day/dawn_" + which), steps(*words)]


# --- Dinner Is Served --------------------------------------------------------------------------

DINNER = {"whole": (6, 2, 2), "short": (2, 1, 1)}


def the_table(which, then):
    """The party's own eyes again, from its place in the table: Maren at its collar, and then the mouth."""
    secs = DINNER[which]
    a, end = starts(secs)
    t = sc.Timeline("served_" + which, end)
    m = sc.one(sc.MAREN)
    t.on(0, "function " + sc.own("seated"), "function " + sc.own("faces/smiling"), *sc.all_look(*sc.HEADS))
    t.on(2, sc.placed("tp %s %s 0 26" % (m, table.at(sc.MAREN_AT[0], table.WALK, sc.MAREN_AT[1]))))
    for tug in (30, 48, 66) if which == "whole" else (12,):
        for i, d in enumerate((0.06, 0.14, 0.18, 0.10, 0.04, 0.0)):
            t.on(tug + i, sc.placed("tp %s %s 0 30" % (m, table.at(sc.MAREN_AT[0], table.WALK, sc.MAREN_AT[1] + d))))
        t.on(tug, "execute at %s run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.2" % m)
    t.on(a[1] - 6, *sc.all_look(136, 92, 240.5))
    t.on(end, "function " + sc.own("strike"))
    t.save()
    eye = (118, 85, 240)
    shots = [table.shot(secs[0], [eye, eye], (118, 85, 238)), table.shot(secs[1], [eye, eye], (134, 91, 240)), table.black(secs[2])]
    words = [(0, [built("guest-at-table"), clip("guest-at-table", "lean")]),
             (a[1], [clip("guest-at-table", "swallow"), sound("entity.ravager.roar", "table", 3.0, 0.5)]),
             (a[2], [sound("entity.evoker_fangs.attack", "table", 3.0, 0.5), clip("guest-at-table", "gone")])]
    if which == "whole":
        words += [(16, [said("The table again. The ropes again.")]), (70, [said("\"There. Now you're presentable.\"")]),
                  (a[2] + 14, card("Dinner Is Served"))]
    else:
        words += [(a[2] + 4, card("Dinner Is Served"))]
    return [{"type": "cutscene", "party": "absent", "shots": shots, "then": then}, run("day/served_" + which), steps(*words)]


def the_stone(id, then):
    """A year later, the smithy's yard: whose was this?"""
    a, end = starts((8,))
    t = sc.Timeline("stone_" + id, end)
    x, y, z = SPOT["later-yard"]
    cast(t, 1, [("whet", "runa", "later-yard", x + 0.5, y, z + 0.2, 180), ("smith", "torvald", "later-yard", x + 2.4, y, z - 1.2, 70)])
    sc.write("end/make_blade", [from_mark("later-yard", 'summon minecraft:item_display ~ ~ ~ {Tags:["%s","%s_blade"],'
                                'item:{id:"minecraft:iron_sword"},item_display:"fixed",transformation:{translation:[0f,0f,0f],left_rotation:[0.7071f,0f,0f,0.7071f],'
                                'right_rotation:[0f,0f,0f,1f],scale:[1f,1f,1f]}}' % (OWN, OWN), x, y, z), from_mark("later-yard", "tp %s {at}" % (WHO % ("item_display", "blade")), x + 0.5, y + 1.25, z - 1.4)])
    for k in range(2, 24, 3):
        t.on(k, "execute unless entity %s run function %s" % (WHO % ("item_display", "blade"), sc.own("end/make_blade")))
    for k in range(20, 70, 8):
        t.on(k, sc.heard("block.grindstone.use", 0.7, 0.9 + 0.02 * k / 8))
    gone(t, end)
    t.save()
    return [*town.later_year(), {"type": "cutscene", "party": "absent", "shots": [
        shot("later-yard", 8, [(x, y + 2, z - 4), (x + 1, y + 2, z - 4)], (x, y + 1, z - 1))], "then": then}, run("day/stone_" + id), steps(
            (14, [said("A year later.")]), (62, [said("\"Whose was this?\"")]), (108, [said(" "), say("\"Some earlier guests left them.\"", "actionbar")]))]


# --- A Chair at the Table --------------------------------------------------------------------------

def the_quay(which, then):
    a, end = starts((6 if which == "whole" else 4,))
    t = sc.Timeline("landing_" + which, end)
    x, y, z = SPOT["later-boat"]
    cast(t, 1, [("lands_%d" % k, who, "later-boat", x + dx + 0.5, y, z + dz + 0.5, yaw)
                for k, (who, dx, dz, yaw) in enumerate((("kettil", 0, -2, 180), ("fenna", 1, 1, 150), ("sverre", -1, 3, 200)))])
    if which == "whole":  # the one who walks up to the party, and stays until the party has said its line
        gx, gy, gz = SPOT["later-guest"]
        cast(t, 1, [("hello", "runa", "later-guest", gx + 0.5, gy - 1, gz + 0.5, 180)])
    tune(t, 6, end)
    if which == "short":
        gone(t, end)
    t.save()
    gx, gy, gz = SPOT["later-stand"]
    words = steps((16, [said("A year later. A fine day.")]), (72, [said("New guests are landing.")])) if which == "whole" else steps(
        (14, [said("\"Perfect timing!\""), sound("block.wood.step", "later-stand", 1.0, 1.0)]), (50, [say(" ", "title"), say("A Chair at the Table", "subtitle")]))
    return [{"type": "cutscene", "party": "absent", "shots": [shot("later-stand", 6 if which == "whole" else 4, [
        (gx + 5, gy + 4, gz - 3), (gx + 3, gy + 3, gz - 2)], (gx - 3, gy, gz + 18))], "then": then}, run("day/landing_" + which), words]


ASKS = "\"Hello! Is this Kelderby?\""


def functions():
    for w in NEWCOMERS:
        shutil.copyfile(os.path.join(os.path.dirname(CAMPAIGN), "foot-of-the-mountain", "skins", w + ".png"), os.path.join(CAMPAIGN, "skins", w + ".png"))
    who, there = WHO % ("mannequin", "hello"), "execute positioned {{pos:anchor/later-guest}} run "
    sc.write("end/greets", ["# While the party stands on next year's quay: she turns to whoever is nearest, and asks again if nobody answers.",
                            "execute unless score {{score:state/year-later}} matches 1 run return 0",
                            "execute as %s at @s if entity @a[gamemode=adventure,distance=..24] run rotate @s facing entity @p[gamemode=adventure] eyes" % who,
                            "scoreboard players add greets %s 1" % sc.S, "execute if score greets %s matches 60.. run scoreboard players set greets %s 0" % (sc.S, sc.S),
                            "execute if score greets %s matches 10 run %s" % (sc.S, there + tells.cue("is-this-kelderby", ASKS)),
                            "execute if score greets %s matches 10 run %s" % (sc.S, there + "playsound minecraft:entity.villager.ambient neutral @a ~ ~ ~ 1 1.3"),
                            "schedule function %s 2t" % sc.own("end/greets")])
    sc.write("end/gone", ["kill @e[type=minecraft:mannequin,tag=%s]" % OWN, "kill @e[type=minecraft:item_display,tag=%s]" % OWN])


def actors():
    """Bodies nobody sees stand: a face ships only with a declaration that names it. They are declared away from the
    later quay, where one would stand in front of what the party presses."""
    return [{"id": "actor/newcomer-" + w, "entity": "minecraft:mannequin", "anchor": "anchor/later-yard", "skin": {"model": MODELS[w], "texture_id": w}}
            for w in NEWCOMERS]


def assemblies():
    return [{"id": "assembly/guest-at-table", "rig": "rig/%s-angler" % NAME, "at": {"anchor": "anchor/table", "offset": [20, angler.LIFT - 1, 0]},
             "facing": "west", "initial": "gone", "seen_from": 64}]


def floor_at_sea():
    """The party stands on the later quay, and a party can only be set down where the shipped world has floor (DW1141): a
    floor nobody sees, under where the set is laid."""
    return {"id": "batch/a-floor-at-sea", "area": "area/site", "note": "Barrier under the later quay, which an ending lays.", "edits": [
        {"verb": "select", "name": "region/later-floor", "shape": {"kind": "box", "frame": {"kind": "anchor-relative", "anchor": "anchor/later-stand"},
                                                                    "min": [-3, -1, -2], "max": [3, -1, 5]}},
        {"verb": "fill", "region": "region/later-floor", "recipe": {"blocks": [{"block": "minecraft:barrier", "weight": 1.0}]}}]}
