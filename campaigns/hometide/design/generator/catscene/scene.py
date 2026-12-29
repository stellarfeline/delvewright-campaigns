"""The scene itself: what is seen, cut by cut, what starts it, and what it leaves.

Two things bring her, and only once her last step is done: the whole party falls to the Guest, or waits for it to stand. Each
puts `state/breakfast` to 1 and says which it was. From there the scene hands itself on by `kelda-phase`, a score of its own
functions, and it ends the evening itself: `play/the-cats-breakfast` states that it does, with nobody touching anything."""
import angler
import endings
import stagecraft as sc
import table
import town
from acts import *
from catscene import lines, stage
from catscene.stage import AT, BLOW, CRASH, DISHES, PUSH, S, SECOND
from dsl import *
from faces import TABLE as GUESTS, napkin, put as dot, read, write_png
from guest import only
from table import MID, TOP, WALK, black, mark, shot

RIGS = {"guest": ((20, stage.rigs.LIFT - 1, 0), "west"), "paw": ((20, -1, 0), "west"), "platter": ((0, 0, 0), "east"), "bones": ((12, -1, 10), "east"),
        "last-piece": ((-4, 0, 0), "west"), **{n: ((x - table.BASE[0], 0, 0), "south") for n, x in DISHES.items()}}
SKIES = [{"id": "atmosphere/after-the-tide", "precipitation": "none", "attributes": {
    "audio/background_music": {}, "visual/sky_color": "#8fc4f0", "visual/fog_color": "#f2dcc0", "visual/fog_start_distance": 60.0, "visual/fog_end_distance": 220.0}},
    {"id": "atmosphere/lights-out", "precipitation": "none", "attributes": {  # nothing to see, however near it stands
        "audio/background_music": {}, "visual/sky_color": "#000000", "visual/fog_color": "#000000", "visual/fog_start_distance": 0.0,
        "visual/fog_end_distance": 0.1, "visual/sky_fog_end_distance": 0.1, "visual/cloud_color": "#00000000", "visual/cloud_fog_end_distance": 0.1,
        "visual/star_brightness": 0.0, "visual/sky_light_color": "#000000", "visual/sky_light_factor": 0.0, "visual/water_fog_color": "#000000",
        "visual/water_fog_start_distance": 0.0, "visual/water_fog_end_distance": 0.1}}]
HUSH = {"type": "stop-sound"}
BREAKS = 8  # ticks the wave is seen before it is dark
SERVED = (1, 5, 4)  # the main course: dark, the table, the cat beside it


def f(name):
    return run("day/breakfast/" + name)


def said(tick, text, ticks=60):
    """A line along the bottom of the picture, for as long as it is wanted: the game takes one away after three seconds."""
    return [(tick + k, [say(text, "actionbar")]) for k in range(0, max(1, ticks - 40), 35)]


def from_table(name, x, y, z, volume=1.0, pitch=1.0, category="block"):
    return sound(name, ("table", x - table.BASE[0], y - table.BASE[1], z - table.BASE[2]), volume, pitch, category)


def smoke(name, x, y, z, count, spread, speed=0.0):
    return puff(name, ("table", x - table.BASE[0], y - table.BASE[1], z - table.BASE[2]), count, spread, speed)


def below(seconds):
    """Under the floor of the world, while the ground round the table is on its way to whoever comes from the other end of the town:
    what has not come yet has a sky of its own. It looks level, since at midnight the sun is straight below and the moon straight above."""
    x, _, z = table.DARK
    return shot(seconds, [(x, -66, z)], (x + 40, -66, z))


EYES = [32, 148, 32]  # around the square and down through the black under it: every place the scene looks from while the lights are out


def lights_out():
    """Black, for everybody: a weather nothing can be seen through, wherever the scene puts their eyes. At midnight,
    since the glow of a sunset goes by the clock and shines through any weather."""
    return [town.sky("lights-out", "node-square", EYES),
            {"type": "set-time", "time": {"daytime": 18000}}]


def lights_on():
    return [town.sky("drowned", "node-square", EYES), {"type": "set-time", "time": {"daytime": town.NIGHT}}]


def cut(shots, then, party="absent"):
    return {"type": "cutscene", "party": party, "shots": shots, "then": then}


# --- what brings her ------------------------------------------------------------------------------

def she_is_coming(way, t):
    """From tick `t`: a wave breaks over everybody, and while it is still falling the scene's own dark begins (`again`), a cutscene
    that holds every one of them from there. What the harbour loses, it loses in that dark."""
    return [(t, [put("guest", 1), {"type": "despawn-wave", "wave": "wave/guest"}, f("wave")]),
            (t + BREAKS, [*lights_out(), f("here")]), (t + BREAKS + 5, [run("night/guest/fresh"), run("night/guest/gone"), clip("guest", "gone")])]


def comes(id, on, needs, way, *rows, t=0, forbids=()):
    return {"id": "trigger/" + id, "on": on, "once": True, **gate(["cat-hair", *needs], forbids or [w for w in endings.WAYS if w != way]),
            "effects": [put("breakfast", 1), flag(way), steps(*rows, *she_is_coming(way, t))]}


def ways_in():
    up = angler.TICKS["rise"]
    return [comes("she-comes-to-the-fallen", {"on": "wipe"}, ["guest-struck"], endings.WAYS[0], t=4, forbids=endings.WAYS),
            comes("she-comes-to-the-beaten", endings.LOST, ["guest-struck"], endings.WAYS[0], t=4, forbids=endings.WAYS),
            comes("she-comes-to-the-waiting", {"on": "when", "condition": "condition/guest-rises"}, ["guest-felled", "tide-is-in"], endings.WAYS[1],
                  (0, [put("guest", 5), clip("guest", "rise"), sound("entity.warden.emerge", "guest-stand", 6.0, 0.6),
                       say("The Guest of Honour gets up.", "subtitle"), say(" ", "title")]),
                  (up, [clip("guest", "wait")]),
                  (up + 30, [clip("guest", "burst"), sound("entity.elder_guardian.curse", "guest-stand", 6.0, 0.5),
                             sound("entity.generic.splash", "guest-stand", 6.0, 0.5)]), t=up + 48)]


# --- the table again --------------------------------------------------------------------------------

def again():
    """Everybody expects the black screen. Everything stops, and it does not come."""
    a, end = starts(stage.FIRST.values())
    a = dict(zip(stage.FIRST, a))
    eye = stage.EYE
    beat = [(a["into"] + k, [from_table("entity.warden.heartbeat", 134, 90, 240, 2.0 + 0.02 * k, 0.7 + k / 160)]) for k in (0, 16, 30, 42, 52)]
    return [f("setup"), f("laid"), run("day/sink"), *(clip("dish-" + n, "gone") for n in DISHES),
            *(built("cat-" + r) for r in RIGS), clip("cat-guest", "lean"), *(clip("cat-" + n, "rest") for n in DISHES),
            cut([below(stage.FIRST["dark"]), shot(stage.FIRST["still"], [eye], (118, 85, 238)), shot(stage.FIRST["collar"], [eye, eye], (118, 85, 238)), shot(stage.FIRST["mouth"], [eye, eye], (134, 91, 240)),
                 shot(stage.FIRST["into"], [(122, 87, 240), (131, 90, 240)], (140, 91, 240)), shot(stage.FIRST["held"], [(131, 90, 240)], (140, 91, 240))],
                [{"type": "teleport", "from": "party", "to": mark(table.PLACES[1], WALK, MID)}, f("beside")]),
            f("first"), steps(
        (6, [run("day/hold")]),
        (a["collar"], lights_on()),
        (12, [from_table("block.chain.place", 120, 85, 240, 0.7, 1.8)]),
        *said(a["collar"] + 14, lines.AGAIN[0], 46), *said(a["collar"] + 70, lines.AGAIN[1], 46),
        (a["collar"] + 30, [from_table("block.chain.hit", 121, 85, 241, 0.8, 1.7)]),
        (a["collar"] + 88, [from_table("entity.warden.ambient", 138, 90, 240, 2.0, 0.6)]),
        (a["mouth"] - 6, [clip("cat-guest", "open"), from_table("entity.warden.nearby_closest", 134, 90, 240, 3.0, 0.5)]),
        (a["mouth"] + 14, [from_table("entity.ravager.roar", 134, 90, 240, 3.0, 0.5)]), *beat,
        (a["held"], [HUSH]))]


def touched(n, *effects):
    return {"id": "trigger/touched-%d" % n, "on": {"on": "when", "condition": "condition/touched-%d" % n}, "once": True, "effects": list(effects)}


def her_talk():
    """All they can do is click on her."""
    hers = lambda volume=0.7: from_table("entity.cat.stray_ambient", 121, 85, 241, volume, 0.8, "neutral")
    return [touched(1, steps(*said(0, lines.PURR, 60))), touched(2, hers(), steps(*said(0, lines.DONT, 60))),
            touched(3, f("smell"), steps(*said(10, lines.SNIFFS, 40), *said(54, lines.MINE, 50), (56, [hers(0.5)]), (112, [f("phase_3")])))]


# --- the dinner, inspected ------------------------------------------------------------------------------

def inspects(lengths):
    x = DISHES
    row = lambda n, cx, cy, cz, look: shot(SECOND[n], [(cx, cy, cz)], look)
    # from where the dish will go: the dish, the cat behind it, and behind her those who are watching
    dish = lambda n: row(n, x[n] - 2, 86, 242, (x[n], 85, 240))
    shots = [dish("chicken"), dish("stew"), dish("cakes"), row("rows", 133, 87, 240, (122, 84, 240)), row("head", 125, 85, 241, (137, 88, 240)),
             row("cat", 132, 85, 241, (131, 85, 240)), shot(SECOND["guest"], [(123, 92, 240), (124, 93, 240)], (137, 95, 240)),
             row("again", 125, 85, 241, (137, 88, 240)), row("maren", 130, 86, 240, (129, 85, 238)), row("answer", 130, 85, 239, (131, 85, 240)),
             row("paw", 117, 96, 262, (137, 90, 240)), black(SECOND["dark"]),
             # and straight on into the main course: one cutscene, so nobody has their own eyes back in the dark
             black(SERVED[0]), shot(SERVED[1], [(129, 88, 245), (128, 87, 245)], (119, 87, 240)), shot(SERVED[2], [(127, 85, 242)], (120, 86, 241))]
    rows = []
    for n in x:
        hit = CRASH[n]
        rows += [(PUSH[n] - 1, [clip("cat-" + n, "push")]),
                 (hit, [from_table("block.glass.break", x[n], 84, 242, 1.4, 0.9), from_table("block.decorated_pot.shatter", x[n], 84, 242, 1.2, 1.1),
                        smoke("poof", x[n], 84, 242, 6, (0.2, 0.05, 0.2), 0.02)]), *said(hit + 12, lines.FELL, 40)]
        rows += [(PUSH[n] + k, [from_table("block.stone.place", x[n], 85, 241, 0.7, 1.9)]) for k in {"chicken": (0, 13, 26), "stew": (0, 10), "cakes": (0,)}[n]]
    hit = BLOW + lengths["paw"]
    guest_says = lambda name, volume, pitch: from_table(name, 137, 91, 240, volume, pitch)
    return [f("second"), cut(shots, [{"type": "teleport", "from": "party", "to": mark(112, WALK, MID)}, f("phase_5")]), steps(
        *rows,
        (AT["head"] + 8, [clip("cat-guest", "stare")]), (AT["head"] + 10, [guest_says("entity.warden.ambient", 1.2, 1.4)]),
        *said(AT["cat"] + 14, lines.GENEROUS, 62),
        (AT["guest"] + 8, [clip("cat-guest", "shut")]), *said(AT["guest"] + 10, lines.MISSING, 88),
        (AT["guest"] + 70, [clip("cat-guest", "glance"), guest_says("entity.generic.eat", 1.5, 0.5)]),
        *said(AT["again"] + 8, lines.HERSELF[0], 52), *said(AT["again"] + 62, lines.HERSELF[1], 54),
        *said(AT["maren"] + 8, lines.PROMISED, 64),
        *said(AT["answer"] + 18, lines.HUNGRY[0], 48), *said(AT["answer"] + 72, lines.HUNGRY[1], 86),
        # the sky
        (AT["paw"] + 8, [HUSH, clip("cat-guest", "up")]), (BLOW, [from_table("item.trident.riptide_3", 138, 100, 240, 3.0, 0.5)]),
        (BLOW, [clip("cat-paw", "fall")]), (hit - 2, [clip("cat-guest", "flat")]),
        (hit, [HUSH, from_table("entity.generic.explode", 138, 86, 240, 3.0, 0.5), from_table("block.wool.fall", 138, 86, 240, 3.0, 0.5),
               smoke("explosion", 138, 85, 240, 8, (6, 0.6, 6)), smoke("campfire_cosy_smoke", 138, 85, 240, 60, (8, 0.4, 8), 0.05)]),
        (hit + 46, [f("lamps_out"), from_table("block.candle.extinguish", 120, 90, 240, 3.0, 0.7)]),
        # nothing; and then one sizzle
        (AT["dark"], [HUSH, clip("cat-paw", "gone"), clip("cat-guest", "gone")]),
        (AT["dark"] + 22, [sound("block.lava.extinguish", volume=1.0, pitch=0.8), sound("block.fire.extinguish", volume=1.0, pitch=0.6)]),
        (AT["dark"] + 45, [clip("cat-platter", "served"), *(clip("cat-" + n, "gone") for n in x), table.FREE, run("day/face-out")]),
        (stage.SECOND_ENDS, [f("phase_4")]))]


def served():
    """Lamps up, in the last shots of the cutscene that began with her inspection."""
    a, end = starts(SERVED)
    steam = [(a[1] + k, [smoke("campfire_cosy_smoke", 118, 89, 240, 3, (2.2, 0.4, 1.0), 0.01), smoke("cloud", 118, 88, 240, 4, (2.4, 0.4, 1.0), 0.01)])
             for k in range(0, 180, 8)]
    return [f("third"), steps(
        (a[1], [f("lamps_up"), from_table("block.note_block.bell", 118, 88, 240, 2.0, 1.4), from_table("block.fire.extinguish", 118, 87, 240, 0.7, 1.2)]),
        *steam, *said(a[2] + 10, lines.FIRST, 66))]


def breakfast():
    a, end = starts((2, 6, 5))
    gulls = [(a[1] + k, [from_table("entity.parrot.ambient", x, 94, 232, 1.0, p, "neutral")]) for k, x, p in ((8, 112, 1.6), (52, 130, 1.9), (96, 104, 1.7))]
    return [cut([black(2), shot(6, [(108, 104, 230), (110, 103, 231)], (126, 84, 246)), shot(5, [(112, 87, 243)], (115, 84, 239))],
                [f("last_click")], "present"), steps(
        (4, [HUSH, clip("cat-platter", "gone"), clip("cat-bones", "lie"), clip("cat-last-piece", "rest"), f("morning"),
             {"type": "set-time", "time": {"daytime": 1200}},
             town.strip("after-the-tide", 0)]), *town.far_sky("after-the-tide", 4),
        *gulls, (a[2] - 1, [f("offers")]), (a[2] + 19, [clip("cat-last-piece", "offer")]),
        *((a[2] + 19 + k, [from_table("block.stone.place", 114, 85, 240, 0.7, 1.9)]) for k in (0, 12, 24)))]


def last_word():
    # the Guest is down for good: a party that never felled it itself is done with it too. The trigger that closes the evening
    # may not say so, or the build finds no run that ends on a chair and leaves her out.
    return [put("guest", 5), from_table("entity.cat.purr", 114, 86, 238, 1.0, 0.9, "neutral"), steps(
        *said(0, lines.PURR, 75), (84, [say(" ", "title"), say(lines.TITLE, "subtitle")]), (170, [f("eaten")]))]


def closing():
    """The end of the evening, one for each way she came: the build pays a flag with the act that sets it, so each asks for its own.
    A party that never heard Maren's offer is not told now that it had a choice: the cat has made it."""
    return [dict(on("breakfast-over", [flag(endings.closes(4)), flag("evening-over")]),
                 id="trigger/breakfast-over-" + way, **gate([way])) for way in endings.WAYS]


# --- faces -------------------------------------------------------------------------------------------------

def staring(rows):
    """Eyes wide and mouth open, on the hat's layer."""
    dark, white = tuple(int(v * 0.45) for v in rows[12][11 * 4:11 * 4 + 3]), (240, 236, 224)
    napkin(rows)
    for x in (9, 13):
        for d in (0, 1):
            dot(rows, x + d + 32, 11, white), dot(rows, x + d + 32, 12, white)
    dot(rows, 10 + 32, 12, (20, 20, 24)), dot(rows, 13 + 32, 12, (20, 20, 24))
    for x in (11, 12):
        dot(rows, x + 32, 14, dark), dot(rows, x + 32, 15, dark)


def faces():
    """A face ships only with a declaration that names it: bodies nobody ever sees stand."""
    import os
    from faces import FROM
    for who in GUESTS:
        w, hh, rows = read(os.path.join(FROM, who + ".png"))
        staring(rows)
        write_png(os.path.join(CAMPAIGN, "skins", who + "-staring.png"), w, hh, rows)
    return [{"id": "actor/%s-staring" % w, "entity": "minecraft:mannequin", "anchor": "anchor/later-yard", "skin": {"model": m, "texture_id": w + "-staring"}}
            for w, (m, _) in GUESTS.items()]


# --- the part ----------------------------------------------------------------------------------------------

def counted(id, *test):
    return {"id": "condition/" + id, "subject": "party", "test": ["if score %s %s matches %s" % (n, S, v) for n, v in test],
            "note": "content/function/day/breakfast/ keeps it."}


def on(condition, effects):
    return {"id": "trigger/" + condition, "on": {"on": "when", "condition": "condition/" + condition}, "once": True, "effects": effects}


def part():
    lengths = stage.save()
    return {
        # The real Maren stands by this table all night. The one in the scene is the scene's own, and by morning there is nobody. Only
        # a quest may send a body away; this one is the last there is, and says nothing.
        "quests": [quest("the-cats-breakfast", 3, "The cat comes to dinner.", [
            task("when", "she-is-here", "square", condition="condition/she-is-here", look={"announcement": "hidden"})],
            "the-cats-place", optional=True, done=[leave("maren-by-night")]),
            quest("the-cats-word", 3, "The cat comes to dinner.", [
                task("when", "she-has-eaten", "square", condition="condition/breakfast-over", needs=[endings.closes(4)], look={"announcement": "hidden"})],
                "the-cats-breakfast", optional=True, done=[endings.complete(4)])],
        "state": [{"id": "state/breakfast", "scope": "party", "initial": 0, "note": "1 from the moment she comes."}],
        "conditions": [{"id": "condition/she-is-here", "subject": "party", "test": ["if score {{score:state/breakfast}} matches 1"]}, counted("she-comes", ("kelda-phase", 1)),
                       *(counted("touched-%d" % n, ("kelda-clicks", n)) for n in (1, 2, 3)), counted("she-inspects", ("kelda-phase", 3)),
                       counted("the-main-course", ("kelda-phase", 4)), counted("the-morning", ("kelda-phase", 5)), counted("her-last-word", ("kelda-clicks", 101)),
                       counted("breakfast-over", ("kelda-over", 1))],
        "triggers": [*ways_in(), on("she-comes", again()), *her_talk(), on("she-inspects", inspects(lengths)), on("the-main-course", served()),
                     on("the-morning", breakfast()), on("her-last-word", last_word()),
                     *closing()],
        "plays": [{"id": "play/the-cats-breakfast", "given": gate(["cat-hair"]), "steps": [{"do": "wait", "ticks": 3600}],
                   "then": {"condition": "condition/breakfast-over"}, "within": 1200, "note": "Nobody touches her: she goes on by herself."}],
        "actors": faces(),
        "assemblies": [{"id": "assembly/cat-" + r, "rig": "rig/%s-cat-%s" % (NAME, r), "at": {"anchor": "anchor/table", "offset": list(at_)}, "facing": facing,
                        "initial": "gone", "seen_from": 128} for r, (at_, facing) in RIGS.items()]}
