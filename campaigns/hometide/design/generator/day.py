"""The day: the first lamp, the errands, supper and the turn, up to the night's first fire."""
import endings
import town
from dsl import *

# An errand can be done until supper is served.
BY_DAY = dict(forbids=["feast-begun"])
SERVED = "Supper is over."


def helper(id, name, where, doing, persona, texture, model="wide"):
    """A townsperson by day. By night they are among the monsters, and `night.py` has them."""
    return person(id, name, where, persona, {"ashore": [stands(where, doing, id + "-day")], "the-turn": GONE}, texture, model)


def errand(id, goal, ask, do, flagged):
    """An optional errand: whom to ask, what to do, and the flag it leaves for the night."""
    return quest(id, 1, goal, [t for t in (ask, do) if t], "first-lamp", optional=True, done=[flag(flagged)],
                 opens=beat("opens", goal))


def ask(id, name, node, hint):
    return task("talk-to", "ask-" + id, node, "Talk to " + name, hint, npc="npc/" + id,
                told=beat("learns", name + " says what wants doing."), **BY_DAY)


def use(id, node, anchor, block, title, hint, done, told):
    return task("interact", id, node, title, hint, anchor="anchor/" + anchor, prop=prop(block),
                answers={"not_yet": "Not just now.", "done": done}, told=told, **BY_DAY)


def part():
    errands = [
        errand("the-lamps", "Hang the street lamps with Tove.", ask("tove", "Tove", "street-3", "On the main street."),
               use("hang-the-lamps", "street-4", "sign-tavern", "iron_chain", "Use the lamp cord", "On the main street.",
                   "The street lamps are up.", beat("opens", "The street lamps are hung.")), "lamps-hung"),
        errand("the-barrels", "Shift the barrels with Hanne.", ask("hanne", "Hanne", "street-5", "On the main street."),
               use("shift-the-barrels", "smithy", "forge-counter", "barrel", "Use the barrel sled", "By the smithy.",
                   "The barrels stand at the top of the street.", beat("opens", "The barrels are shifted.")), "barrels-up"),
        errand("the-weapons", "Sharpen the old weapons for show.", None,
               use("sharpen-the-weapons", "smithy", "forge-anvil", "grindstone", "Use the grindstone", "In the smithy.",
                   "They are as sharp as they will go.", beat("opens", "The old weapons are sharpened.")), "weapons-sharp"),
        errand("the-bell", "Mend the bell with Brann.", ask("brann", "Brann", "cathedral", "At the cathedral."),
               use("mend-the-bell", "cathedral", "forecourt-bell", "bell", "Use the bell rope", "At the cathedral.",
                   "The bell is mended.", beat("opens", "The bell is mended.")), "bell-mended"),
        errand("the-dishes", "Cook the side dishes with Sigurd.", ask("sigurd", "Sigurd", "bakery", "In the bakery."),
               use("cook-the-dishes", "bakery", "bakery-counter", "smoker", "Use the oven", "In the bakery.",
                   "The dishes are done.", beat("opens", "The side dishes are cooked.")), "dishes-cooked"),
        errand("the-oil", "Carry oil up to the lighthouse.", None,
               use("fill-the-lighthouse", "lighthouse", "lamp-room", "lantern", "Use the lamp", "Up the lighthouse.",
                   "The lamp is full.", beat("opens", "The lighthouse lamp is filled.")), "oil-carried")]
    return {
        "quests": [
            quest("first-lamp", 1, "Hang the lamp over the long table.", [
                task("interact", "hang-the-first-lamp", "square", "Use the winch", "On the square.",
                     anchor="anchor/stage", prop=prop("lever[face=floor,facing=east,powered=false]"),
                     answers={"not_yet": "The winch for the lamp over the long table.", "done": "The lamp is up."},
                     told=beat("opens", "A lamp hangs over the long table, and its cord is tied by the party."))],
                "ashore", done=[flag("lamp-hung"), leave("maren"), spawn("maren-at-table")],
                opens=beat("opens", "There is a lamp to hang.")),
            *errands,
            quest("the-feast", 1, "Sit down to supper.", [
                task("talk-to", "sit-down", "square", "Talk to Maren", "At the long table, when you have done enough.",
                     npc="npc/maren-at-table", told=beat("opens", "The party sits down to supper."))],
                "first-lamp", opens=beat("opens", "Supper is whenever the party likes."),
                after_each={"sit-down": [
                    flag("feast-begun"), {"type": "enter-mode", "mode": "mode/at-the-table"},
                    scene("day/supper", "Supper in the square. The townsfolk don't touch a bite. \"Guests first. We can wait.\""),
                    when(scene("day/her-chair", "The cat takes your chair. \"This is the cat's.\" You eat standing up."), ["sheet-down"]),
                    scene("day/false-credits", "Dancing, credits, a black screen."),
                    scene("day/the-turn", "\"The guest of honour? Oh, no, dear. Not you. The guest of honour's just coming ashore.\""),
                    *(leave(h) for h in ("tove", "hanne", "brann", "sigurd")),
                    *town.falls_down()]}),
            quest("the-turn", 2, "Pull the cord, and get off the table.", [
                task("interact", "pull-the-cord", "square", "Use the lamp cord", "Over your head.",
                     anchor="anchor/cake-table", prop=prop("tripwire"),
                     answers={"not_yet": "The long table, laid for tonight.", "done": "The lamp has come down."},
                     told=beat("survives", "The lamp comes down, the ropes burn through, and the party is loose."))],
                "the-feast", opens=beat("learns", "The whole town means to serve the party for dinner."),
                done=[flag("first-fire-lit"), bonfire("stable-yard"), {"type": "spawn-wave", "wave": "wave/street"}])],
        "people": [
            person("maren-at-table", "Maren", at("node-square", -8, 0, 2),
                   ("the harbour mistress, who keeps the guest list", "seat every guest for supper",
                    "brisk, kind, always counting heads"), {
                "the-lamps": [stands(at("node-square", -8, 0, 2), "laying the long table", "maren-table")],
                "the-feast": [stands(at("node-square", -8, 0, 2), "laying the long table", "maren-table")],
                "the-turn": [stands(at("node-square", -8, 0, 2), "sitting by with her guest list; nobody can fight her",
                                    ["Don't mind me, dear."])]}, "hedda", "slim", later=True),
            helper("tove", "Tove", at("node-street-3", 2, 0, 0), "winding lamp cord",
                   ("the lamplighter", "see every lamp lit by dark", "cheerful, out of breath"), "sanna", "slim"),
            helper("hanne", "Hanne", at("node-street-5", 2, 0, 0), "leaning on a barrel, laughing",
                   ("the ferryman's widow, strong as a horse", "get the drink up the hill", "laughs at everything"),
                   "elin", "slim"),
            helper("brann", "Brann", at("node-cathedral", 2, 0, 0), "arguing with a bell rope",
                   ("the bell-ringer", "one good ring tonight", "gives directions, all wrong"), "vidar"),
            helper("sigurd", "Sigurd", at("node-bakery", 2, 0, 0), "cooking for fifty",
                   ("the cook", "see everybody eat", "\"Have some more!\""), "oskar")],
        "dialogues": [
            talk("maren-at-table", node("maren-table", "There you are. Sit, sit. Unless there's something you'd still "
                                        "like to finish? The guest of honour isn't here yet.",
                                        option("We're ready for supper.", "sit-down",
                                               "Supper begins, and the day's errands are over."))),
            talk("tove", node("tove-day", "Lamps, all the way down to the water. So nobody loses the way home.",
                              option("We'll hang them.", "ask-tove"))),
            talk("hanne", node("hanne-day", "Barrels! Ha! They go up, and later on we go down.",
                               option("We'll shift them.", "ask-hanne"))),
            talk("brann", node("brann-day", "The rope's gone. One ring for dinner, one when it's over. Up the stair, on "
                               "the left. No, the right.", option("We'll mend it.", "ask-brann"))),
            talk("sigurd", node("sigurd-day", "Chicken, turnips, pumpkin cakes. Fish? ...Have some more!",
                                option("We'll cook them.", "ask-sigurd")))],
        # From the first bite until the ropes burn, nothing else in the town can be done. To the proofs this also says
        # that whatever closes with the day is done before supper: a quest that enters a mode is walked last of its peers.
        "modes": [{"id": "mode/at-the-table", "keeps": ["quest/the-turn"]}],
        "shops": [endings.guest_list("first-fire", "carter-bell", ["first-fire-lit"])]}
