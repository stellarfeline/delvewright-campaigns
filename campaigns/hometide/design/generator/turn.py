"""Supper and the turn: from the first bite to the night's first fire, in one breath.

What moves is in `stagecraft.py`. The beats follow one another by flag: `woken` once the camera is back (awake on the
table, in the party's own eyes), `town-falling`, and `tied` once the cord is in reach. The two in the middle are objectives
nobody is told of: what the story needs hangs on them, so the proofs can date it."""
import stagecraft as sc
import table
import town
from acts import *
from dsl import *
from guest import only
from table import MID, TOP, WALK, black, mark, shot

SUPPER = {"table": 6, "chair": 4, "dance": 6, "street": 5, "black": 4}
AT, SUPPER_ENDS = starts(SUPPER.values())
WAKE, LINE = 190, 74                        # ticks in the party's own eyes; the tick Maren answers
FALL, FALL_ENDS = starts((5, 5))


def said(text):
    return say(text, "subtitle")


# what the day set up (`devices.up`), and who the credits say did it
CREDITS = [("lamp-1", "Lighting: our guests"), ("casks-high", "Drinks: our guests"), (None, "Knives: our guests"),
           ("bell", "Sound: our guests"), ("dish", "Catering: our guests"), ("oil", "Navigation: our guests")]


def credits():
    """The credits thank the party for what it did today, and for nothing else."""
    return [only(say(words, "actionbar"), "up-" + k if k else "four-edges") for k, words in CREDITS]


def supper():
    a = dict(zip(SUPPER, AT))
    chair = (table.CHAIR[0] + 0.5, TOP, table.CHAIR[1] + 0.5)
    cut = {"type": "cutscene", "shots": [
        shot(SUPPER["table"], [(111, 89, 246), (113, 88, 245)], (122, 85, 240)),
        shot(SUPPER["chair"], [(116, 87, 240), (116, 86, 240)], (114, 84, 237)),
        shot(SUPPER["dance"], [(121, 86, 231), (122, 87, 230)], (128, 85, 233)),
        shot(SUPPER["street"], [(122, 96, 256), (122, 104, 262)], (122, 80, 330)),
        black(SUPPER["black"])],
        "then": [flag("woken")]}
    s, b = a["street"], a["black"]
    return [{"type": "set-time", "time": {"daytime": 12700}},
            *(clip("dish-" + d, "rest") for d in ("chicken", "stew", "cakes")),
            when(run("day/cat"), ["sheet-down"]), cut, run("day/supper"), when(steps((3, [run("day/cat")])), ["sheet-down"]), steps(
        (a["table"] + 16, [said("\"Eat, eat!\"")]),
        (a["table"] + 64, [said("Nobody else takes a bite.")]),
        (a["table"] + 92, [said("\"Guests first. We can wait.\"")]),
        (a["chair"] + 10, [when(said("Your chair. \"This is the cat's.\""), ["sheet-down"]),
                           when(said("Your chair, at the foot of the table."), forbids=["sheet-down"])]),
        (a["chair"] + 46, [when(said("You eat standing up."), ["sheet-down"])]),
        (s + 6, card("Hometide", "Starring the whole town")),
        *((s + 20 + 13 * k, [thanks]) for k, thanks in enumerate(credits())),
        (b, card("The End")),
        (b + 30, [said("\"...is it done?\"")]),
        (b + 56, [said("\"Don't poke it.\"")]))]


def awake():
    # wherever a member was, they are in one of the four places now
    return [table.OPEN, {"type": "teleport", "from": "party", "to": mark(table.PLACES[0] + 2, WALK, MID)}, table.CLEARED, run("day/wake"), run("day/face"),
            {"type": "give-effect", "effect": "minecraft:blindness", "seconds": 1, "hide_particles": True,
             "in": {"anchor": "anchor/table", "extent": [2, 2, 1]}},
            {"type": "set-time", "time": {"daytime": town.NIGHT}}, steps(
        *town.far_sky("drowned", 1), (2, [run("day/sink")]),
        (6, [run("day/hold")]),
        (20, [said("You are tied to the long table.")]),
        (LINE, [said("\"The guest of honour?\"")]),
        (LINE + 30, [said("\"Oh, no, dear. Not you.\"")]),
        (LINE + 62, [said("\"They're just coming ashore.\"")]),
        (WAKE, [flag("town-falling")]))]


def falls():
    """The town's own fall first, whatever it shows of itself; then down the street, and the faces."""
    ruin = town.falls_down()
    shown = [64 + s["at_ticks"] for e in ruin if e["type"] == "sequence" for s in e["steps"]
             if any(x["type"] == "cutscene" for x in s["effects"])]
    late = max(shown, default=0)
    cut = {"type": "cutscene", "shots": [
        shot(5, [(122, 96, 256), (122, 94, 254)], (122, 80, 330)),
        shot(5, [(120, 86, 240), (123, 86, 240)], (124, 85, 237))], "then": []}
    return [*ruin, steps(
        (late, [{k: v for k, v in cut.items() if v}, run("day/fall"), sound("block.beacon.deactivate", volume=2.0, pitch=0.5),
                sound("entity.generic.splash", volume=1.5, pitch=0.5)]),
        (late + FALL[1] + 30, [sound("entity.warden.nearby_closest", volume=1.0, pitch=0.7)]),
        (late + FALL_ENDS + 2, [run("day/watched"), flag("tied")]),
        (late + FALL_ENDS + 6, [said("The lamp cord is overhead.")]))]


def pulled():
    """The cord again, at night: what the first lamp taught."""
    fire = [puff("flame", ("table", 2, 0, 0), 120, (2.4, 0.3, 1.4), 0.05), puff("lava", ("table", 2, 0, 0), 16, (2.0, 0.2, 1.0))]
    return steps((0, [flag("cord-struck"), clip("lamp-table", "fall"), sound("block.chain.break", "table", 2.0, 0.7)]),
                 (9, [sound("block.glass.break", "table", 2.0, 0.6), sound("entity.generic.explode", "table", 1.4, 1.2),
                      puff("explosion", ("table", 2, 0, 0), 4, (1.5, 0.5, 1.0)), run("day/burn"), run("day/lamps/out_table"), *fire]),
                 (29, [*fire, sound("block.fire.ambient", "table", 1.6)]),
                 (34, [said("The ropes burn through.")]),
                 (36, [flag("cord-pulled")]))


def tasks():
    """The rest of supper, as the quest's own steps: `(objectives, what each does)`."""
    return ([task("when", "wake-on-the-table", "square", condition="condition/woken", after=["obj/sit-down"], look={"announcement": "hidden"},
                  told=beat("learns", "The party wakes tied down in the middle of the long table.")),
             task("when", "see-the-town-fall", "square", condition="condition/town-falling", after=["obj/wake-on-the-table"], look={"announcement": "hidden"},
                  told=beat("learns", "The pretty town peels away, and what sits at the table was never townsfolk."))],
            {"wake-on-the-table": awake(), "see-the-town-fall": falls()})


def part():
    sc.supper(AT, SUPPER_ENDS)
    sc.wake(WAKE, LINE)
    sc.fall(FALL, FALL_ENDS)
    sc.write("watched", ["# Everybody at the table, looking at the party. The party, side by side, looks up past its neighbours, at the lamp cord."]
             + sc.all_look(*sc.HEADS)
             + ["execute as @a[gamemode=adventure] positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~1.4 ~4.5 ~"])
    return {
        "conditions": [{"id": "condition/" + f, "subject": "party", "test": [flag_set(f)]} for f in ("woken", "town-falling")]}
