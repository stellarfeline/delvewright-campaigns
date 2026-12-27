"""The day: the first lamp, the six errands, and sitting down to supper. Supper itself and what follows is `turn.py`.

Every errand is a thing the hands do, and leaves what it did standing in the town, and a flag for the night. The lamps and
the casks are assemblies the night can use: `assembly/lamp-1..5` (`hang`, `fall`), `assembly/cask-1..6` (`rest`)."""
import devices
import endings
import faces
import night
import rigs
import turn
from acts import *
from dsl import *
from marks import CASKS, LAMPS

# An errand can be done until supper is served.
BY_DAY = dict(forbids=["feast-begun"])
BRANN = ("the bell-ringer", "one good ring tonight", "gives directions, all wrong")
QUIET = {"announcement": "hidden"}
STATIONS = {  # an assembly's own mark, and the clip it stands in from the start
    **{"lamp-%d" % n: (spot("lamp-%d" % n), "lamp", "rest") for n in LAMPS},
    "lamp-table": (spot("table", 2, 0, 0), "lamp", "rest"),
    **{"cask-%d" % n: (spot("cask-%d" % n), "cask-%d" % n, "foot") for n in CASKS},
    **{"dish-" + d: (spot("table", 4 + 3 * k, 0, 0), "dish-" + d, "gone") for k, d in enumerate(("chicken", "stew", "cakes"))},
    "cloth": (spot("table"), "cloth", "laid"),
    "beam": (spot("lamp-room"), "beam", "gone")}


def helper(id, name, where, doing, persona, texture, model="wide"):
    """A townsperson by day. By night they are among the monsters, and `night.py` has them."""
    return person(id, name, where, persona, {"ashore": [stands(where, doing, id + "-day")], "the-turn": GONE}, texture, model)


def errand(id, goal, tasks, flagged, after_each=None, armed="first-lamp", done=()):
    """An optional errand, and the flag it leaves for the night. One thing after another."""
    for before, t in zip(tasks, tasks[1:]):
        t.setdefault("after", [before["id"]])
    return quest(id, 1, goal, tasks, armed, optional=True, done=[flag(flagged)] if flagged else done, opens=beat("opens", goal),
                 after_each=after_each)


def ask(id, name, node, hint):
    return task("talk-to", "ask-" + id, node, "Talk to " + name, hint, npc="npc/" + id,
                told=beat("learns", name + " says what wants doing."), **BY_DAY)


def use(id, node, anchor, block, title, hint, done, told, waits="Not just now.", item=None, needs_it=None, needs=(), look=SHOWN):
    own = {"requires_item": "minecraft:" + item, "takes_item": True} if item else {}
    answers = {"not_yet": waits, "done": done, **({"missing_item": needs_it} if item else {})}
    return task("interact", id, node, title, hint, anchor="anchor/" + anchor, prop=prop(block), answers=answers,
                told=beat("opens", told), needs=needs, look=look, **own, **BY_DAY)


def hands(item, name, looks=None):
    c = {"components": {"minecraft:item_model": "minecraft:" + looks}} if looks else {}
    return {"type": "give-item", "item": "minecraft:" + item, "name": name, **c}


# --- the first lamp ---------------------------------------------------------------

def rise(lamp, at, pitch=0.0):
    """A lamp goes up on its winch, a click at a time, and lights."""
    return [(0, [clip(lamp, "rise")])] + [
        (5 * k, [sound("block.chain.place", at, 1.4, 0.7 + 0.05 * k + pitch)]) for k in range(8)] + [
        (rigs.RISE, [clip(lamp, "hang"), sound("item.flintandsteel.use", at, 1.2, 1.0)])]


def first_lamp():
    up = steps(*rise("lamp-table", "table"), (rigs.RISE, [run("day/lamps/lit_table")]),
               (rigs.RISE + 10, [flag("cord-hangs"), say("Maren, from the steps: Lovely. Now give that cord a tug. We always test it.")]))
    # let go by its cord, and wound up again: what saves the party at night, done once for a joke
    drops = steps((0, [flag("cord-tugged"), clip("lamp-table", "fall"), run("day/lamps/out_table"), sound("block.chain.break", "table", 1.6, 0.8)]),
                  (rigs.FALL, [sound("block.glass.break", "table", 1.8, 0.7), sound("entity.generic.explode", "table", 0.8, 1.4),
                               puff("flame", ("table", 2, 0, 0), 60, (1.0, 0.3, 0.6), 0.03), puff("lava", ("table", 2, 0, 0), 8, (0.8, 0.2, 0.5))]),
                  (30, [say("Maren: There! It has to let go when it's told. That's the only thing that matters about a lamp.")]),
                  (60, [clip("lamp-table", "rest"), sound("block.fire.extinguish", "table", 0.8, 1.2)]),
                  *[(80 + t, e) for t, e in rise("lamp-table", "table")], (80 + rigs.RISE, [run("day/lamps/lit_table")]),
                  (84, [say("Maren: Up it goes again. Remember that cord, dear.")]),
                  (90, [flag("cord-tried")]))
    return {
        "quest": quest("first-lamp", 1, "Hang the lamp over the long table.", [
            task("interact", "hang-the-first-lamp", "square", "Use the winch", "On the square, by the long table.",
                 anchor="anchor/table-winch", prop=prop("grindstone[face=floor,facing=west]"),
                 answers={"not_yet": "The winch for the lamp over the long table.", "done": "The lamp is up."},
                 told=beat("opens", "A lamp hangs over the long table, tied off by the party.")),
            task("when", "try-the-cord", "square", "Use the lamp cord", "It hangs down over the middle of the table.",
                 condition="condition/cord-tried", after=["obj/hang-the-first-lamp"],
                 told=beat("learns", "One pull of its cord brings the lamp down."))],
            "ashore", done=[flag("lamp-hung"), spawn("maren-at-table")], opens=beat("opens", "There is a lamp to hang."),
            after_each={"hang-the-first-lamp": [up]}),
        "trigger": {"id": "trigger/cord", "at": "anchor/table-cord", "on": {"on": "use"}, "once": False,
                    "prop": prop("iron_chain[axis=y,waterlogged=false]"), **gate(["cord-hangs"], endings.WAYS),
                    "answers": {"not_yet": "The cord of the lamp over the table."}, "highlight": {"within": 6},
                    "effects": [when(drops, forbids=["cord-tugged"]), when(turn.pulled(), ["tied"], ["cord-struck"])]}}


# --- the street lamps: a winch at every lamp, and the tune they make going up -------------

TUNE = {1: 0.6, 2: 0.67, 3: 0.75, 4: 0.9, 5: 1.0}


def street_lamps():
    places = {1: "quay", 2: "quay", 3: "street-8", 4: "street-6", 5: "street-5"}
    order = [5, 4, 3, 2, 1]  # down to the water, as Tove says
    tasks = [ask("tove", "Tove", "street-3", "On the main street.")]
    each = {}
    for k, n in enumerate(order):
        tasks.append(use("raise-lamp-%d" % n, places[n], "winch-%d" % n, "grindstone[face=floor,facing=south]",
                         "Use the lamp winches" if not k else "Use the next lamp winch",
                         "Five of them, down the main street to the quay.", "This one is up.", "A street lamp goes up.",
                         "The winch of a street lamp.", look=SHOWN if not k else QUIET))
        at = "lamp-%d" % n
        each["raise-lamp-%d" % n] = [devices.up("lamp-%d" % n), steps(
            *rise("lamp-%d" % n, at, 0.05 * k), (rigs.RISE, [run("day/lamps/lit_%d" % n), sound("block.note_block.bell", at, 2.0, TUNE[n] * 1.2),
                                                             puff("end_rod", ("lamp-%d" % n, 0, 4, 0), 20, (0.6, 0.6, 0.6), 0.05)]))]
    q = errand("the-lamps", "Hang the street lamps with Tove.", tasks, "lamps-hung", each)
    q["quest"]["on_complete"].append(steps((50, [say("Tove: All the way down to the water! Now nobody can lose the way up to us.")])))
    return q


# --- the barrels: heaved off at the bottom, wedged at the top ------------------------------

def barrels():
    roll = lambda n, t0: [(t0, [clip("cask-%d" % n, "up")])] + [
        (t0 + t, [sound("block.wood.step", "cask-%d" % n, 1.6, 0.6)]) for t in range(0, rigs.TICKS[n]["up"], 6)]
    in_place = lambda n, t: (t, [clip("cask-%d" % n, "rest"), sound("block.barrel.close", "cask-%d" % n, 1.6, 0.6)])
    first, second = rigs.TICKS[2]["up"], rigs.TICKS[5]
    rocks = second["up"] + 24
    each = {
        "heave-1": [steps(*roll(2, 0), (first, [clip("cask-2", "teeter"), flag("cask-rocks"), say("Hanne: It won't stay! Get the wedge in, up at the top!")]))],
        "wedge-1": [devices.up("casks-low"), steps(in_place(2, 0), *roll(1, 16), in_place(1, 16 + rigs.TICKS[1]["up"]), *roll(3, 44), in_place(3, 44 + rigs.TICKS[3]["up"]),
                          (20, [say("Hanne: Ha! See that? The others follow, like geese.")]))],
        "heave-2": [steps(*roll(5, 0), (second["up"], [clip("cask-5", "teeter")]), (second["up"] + 12, [say("Hanne: Wedge! Wedge! ...Too late. Mind your toes!")]),
                          (rocks, [clip("cask-5", "slip")]), (rocks + second["slip"], [clip("cask-5", "foot"), sound("block.barrel.close", "heave-2", 2.0, 0.5),
                                                                                       flag("cask-slipped"), say("Hanne: Hahaha! Again. Shoulder under it this time.")]))],
        "shoulder-2": [steps(*roll(5, 0), (second["up"], [clip("cask-5", "teeter"), flag("cask-rocks-again")]))],
        "wedge-2": [devices.up("casks-high"), steps(in_place(5, 0), *roll(4, 16), in_place(4, 16 + rigs.TICKS[4]["up"]), *roll(6, 44), in_place(6, 44 + rigs.TICKS[6]["up"]),
                          (20, [say("Hanne: And there they stay, till somebody lets them go. Don't stand under them when somebody does.")]))]}
    wedge = "spruce_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]"
    q = errand("the-barrels", "Roll the barrels up the hill with Hanne.", [
        ask("hanne", "Hanne", "street-5", "On the main street, by the smithy."),
        use("heave-1", "street-5", "heave-1", wedge, "Use the wedge to let the cask go", "By Hanne, at the foot of the steps.",
            "The rest are Hanne's.", "The first cask goes up the hill.", "The wedge behind Hanne's casks."),
        use("wedge-1", "street-4", "wedge-day-1", wedge, "Use the wedge up at the top", "At the top of the steps, under the cask.", "Wedged tight.",
            "Three casks stand wedged.", "A wedge, with nothing to hold yet.", needs=["cask-rocks"]),
        use("heave-2", "street-2", "heave-2", wedge, "Use the wedge of the next casks", "Further up the main street.",
            "Those have gone up.", "The next cask goes up, and comes down again.", "The wedge behind three more casks."),
        use("shoulder-2", "street-2", "shoulder-2", "stripped_spruce_log[axis=x]", "Use the pole, with a shoulder to it", "Beside the wedge, at the foot of the steps.",
            "Those have gone up.", "Up it goes a second time.", "A pole for heaving casks.", needs=["cask-slipped"]),
        use("wedge-2", "street-1", "wedge-day-2", wedge, "Use the wedge up at the top", "At the top of the steps, under the cask.", "Wedged tight.",
            "Six casks stand at the top of the street.", "A wedge, with nothing to hold yet.", needs=["cask-rocks-again"])],
        "barrels-up", each)
    return q


# --- the blades: a stone, and an ear -------------------------------------------------------

def weapons():
    # A press the engine boxes cannot be an act of a play, and a grindstone's own use opens a screen: the treadle beside it
    # is a button, pressed as it stands, and does the same. Either answers the party; the play works the treadle.
    turning = {"on": {"on": "use"}, "once": False, "answers": {"not_yet": "Torvald's grindstone."}, "effects": [run("day/whet/press")],
               **gate(["stone-turning"], ["weapons-sharp", "feast-begun"])}
    presses = [s for _ in range(4) for s in ({"do": "use-block", "at": "anchor/treadle"}, {"do": "wait", "ticks": 52},
                                             {"do": "use-block", "at": "anchor/treadle"}, {"do": "wait", "ticks": 10})]
    return {
        "quest": errand("the-weapons", "Sharpen the old weapons with Torvald.", [
            ask("torvald", "Torvald", "smithy", "In the smithy, half way down the main street."),
            task("when", "sharpen-the-weapons", "smithy", "Use the grindstone", "Lay a blade on. Take it off while it sings. Four of them.",
                 condition="condition/four-edges", told=beat("opens", "The old weapons are sharp."), **BY_DAY)],
            "weapons-sharp", {"ask-torvald": [flag("stone-turning")], "sharpen-the-weapons": [
                run("day/whet/racked"), say("Torvald: Look at that. Sharp enough to shave a cloud. They'll look a treat on the rack in the square.")]}),
        "condition": {"id": "condition/four-edges", "subject": "party", "test": ["if score blades ht_day matches 4.."],
                      "note": "Counted by content/function/day/whet: a blade taken off the stone while it sings."},
        "triggers": [{"id": "trigger/grindstone", "at": "anchor/forge-anvil", "highlight": {"within": 6},
                      "prop": prop("grindstone[face=floor,facing=west]"), **turning},
                     {"id": "trigger/treadle", "at": "anchor/treadle", "prop": prop("polished_blackstone_button[face=floor,facing=east]"), **turning}],
        "play": {"id": "play/four-edges", "given": gate(["stone-turning"], ["weapons-sharp", "feast-begun"]), "steps": presses,
                 "then": {"condition": "condition/four-edges"}, "within": 40,
                 "note": "Four times: a blade on the stone, taken off while it sings (40 to 79 ticks after)."}}


# --- the bell: a rope that is not where Brann says ---------------------------------------------

def bell():
    mended = [run("day/bell/rope"), devices.up("bell"), steps(
        (0, [sound("item.lead.tied", "bell-rope", 1.5, 0.8)]),
        (20, [say("Brann: Stand back. No, forward. There. Now... LISTEN.")]),
        (50, [sound("block.bell.use", "bell-rope", 4.0, 0.6)]), (53, [sound("block.bell.resonate", "bell-rope", 4.0, 0.7)]),
        (90, [sound("block.bell.use", "bell-rope", 4.0, 0.6)]),
        (110, [say("All down the street the heads come up, smiling. Then, all together, they look out to sea.")]),
        (150, [say("Brann: One ring for dinner. One when it's over. In that order!")]))]
    return [errand("the-bell", "Find the bell a rope, with Brann.", [
        ask("brann", "Brann", "cathedral", "At the cathedral."),
        use("rope-locker", "chandler", "rope-locker", "beehive[facing=north,honey_level=0]", "Use the rope locker",
            "\"At the chandler's, down the hill. You can't miss it.\"", "Empty, but for the note.", "The rope is not at the chandler's.", "Ropes, and none of them yours."),
        use("rain-barrel", "street-2", "rain-barrel", "water_cauldron[level=3]", "Use the rain barrel",
            "\"Lent to the weaver, who left it in the rain barrel.\" On the main street, near the top.", "Only rain in it.", "The rope is not in the rain barrel.", "A rain barrel.")], None, {
            "rope-locker": [say("A note, where a rope should be: \"Lent to the weaver, who left it in the rain barrel. B.\"")],
            "rain-barrel": [say("Rain. And a note, very wet: \"Took it back. Wearing it. B.\"")]},
            done=[leave("brann"), spawn("brann-belted")]),
        errand("the-rope", "Mend the bell with Brann.", [
        task("talk-to", "ask-for-the-rope", "cathedral", "Talk to Brann again", "At the cathedral.", npc="npc/brann-belted",
             told=beat("gains", "Brann is wearing the bell rope."), **BY_DAY),
        use("mend-the-bell", "cathedral", "bell-rope", "iron_chain[axis=y,waterlogged=false]", "Use the bell pull with the rope",
            "Hold the rope, at the foot of the bell tower.", "The bell is mended.", "The bell is mended, and rings.", "A yard of chain, and nothing between it and the bells.",
            "lead", "It wants a rope.")],
        "bell-mended", {
            "ask-for-the-rope": [hands("lead", "The Bell Rope")], "mend-the-bell": mended}, armed="the-bell")]


# --- the dishes: cook one, carry it up, and back for the next --------------------------------------

def dishes():
    def cook(id, anchor, block, title, hint, told):
        return use("cook-" + id, "bakery", anchor, block, title, hint, "That one is done.", told, "Something smells very good.")

    def lay(id, mat, item, what, look=SHOWN):
        return use("lay-" + id, "square", mat, "white_carpet", "Use the mat on the long table", "Hold the dish, and carry it up to the square.",
                   "It looks very good there.", "%s stands on the long table." % what, "A place on the long table.", item, "It wants a dish.", look=look)

    smell = lambda a: [sound("block.smoker.smoke", a, 1.5, 1.0), puff("campfire_cosy_smoke", a, 6, (0.2, 0.3, 0.2), 0.01)]
    down = lambda d: [clip("dish-" + d, "rest"), sound("block.decorated_pot.place", "table", 1.4, 1.1)]
    return errand("the-dishes", "Cook the side dishes with Sigurd.", [
        ask("sigurd", "Sigurd", "bakery", "In the bakery."),
        cook("chicken", "bakery-counter", "decorated_pot[cracked=false,facing=south,waterlogged=false]", "Use the roasting pot", "On the counter, in the bakery.", "The chicken is roasted."),
        lay("chicken", "mat-1", "bone", "The chicken"),
        cook("stew", "cook-stew", "water_cauldron[level=3]", "Use the stew pot", "In the bakery, by the window.", "The turnips are stewed."),
        lay("stew", "mat-2", "bowl", "The stew"),
        cook("cakes", "cook-cakes", "carved_pumpkin[facing=east]", "Use the pumpkin", "In the bakery.", "The cakes are iced."),
        lay("cakes", "mat-3", "paper", "The heap of cakes")],
        "dishes-cooked", {
            "cook-chicken": [hands("bone", "Sigurd's Chicken", "cooked_chicken"), *smell("bakery-counter"), say("Sigurd: Golden! Don't you nibble. Well, nibble. Have some more!")],
            "lay-chicken": down("chicken"),
            "cook-stew": [hands("bowl", "Turnip Stew", "beetroot_soup"), *smell("cook-stew"), say("Sigurd: Turnips. They give a body flavour.")],
            "lay-stew": down("stew"),
            "cook-cakes": [hands("paper", "Pumpkin Cakes", "pumpkin_pie"), *smell("cook-cakes"), say("Sigurd: And the cakes! Is that all you're having? You're skin and bone!")],
            "lay-cakes": down("cakes") + [devices.up("dish"), say("Sigurd, from the bakery door: Beautiful! I couldn't touch a thing myself. Saving room.")]})


# --- the oil: up three hundred steps with a can ------------------------------------------------------

def oil():
    lit = [clip("beam", "turn"), sound("block.iron_door.open", "lens", 1.5, 0.6), sound("block.beacon.activate", "lens", 3.0, 0.8), steps(
        (30, [say("The beam goes round over the roofs, over the harbour, and out to sea.")]))]
    return errand("the-oil", "Carry oil up to the lighthouse.", [
        use("take-the-oil", "quay", "oil-can", "decorated_pot[cracked=false,facing=south,waterlogged=false]", "Take the oil can",
            "On the quay. A label: \"For the lighthouse. Bad knees. Thank you.\"", "The oil has gone up.", "The party takes the lighthouse's oil.", "Oil for the lighthouse."),
        use("fill-the-lighthouse", "lighthouse", "lamp-room", "lantern[hanging=false,waterlogged=false]", "Use the lamp with the oil can",
            "Hold the oil can. At the very top of the lighthouse.", "The lamp is full.", "The lighthouse lamp is filled.", "The great lamp. It is dry.", "bucket", "It wants oil."),
        use("turn-the-lens", "lighthouse", "lens", "grindstone[face=floor,facing=east]", "Use the lens crank", "Beside the lamp.",
            "Round and round it goes.", "The lighthouse shines out to sea.", "The crank that turns the lens.")],
        "oil-carried", {"take-the-oil": [hands("bucket", "The Oil Can", "lava_bucket"), sound("item.bucket.fill", "oil-can", 1.0, 0.8)],
                        "fill-the-lighthouse": [sound("item.bucket.empty_lava", "lamp-room", 1.2, 1.0), puff("flame", ("lamp-room", 0, 1, 0), 30, (0.3, 0.3, 0.3), 0.02)],
                        "turn-the-lens": [devices.up("oil"), *lit]})


def part():
    lamp, blades, evening = first_lamp(), weapons(), turn.part()
    rest, each = turn.tasks()
    return {
        "quests": [
            lamp["quest"], street_lamps(), barrels(), blades["quest"], *bell(), dishes(), oil(),
            quest("the-feast", 1, "Sit down to supper.", [
                task("talk-to", "sit-down", "square", "Talk to Maren", "At the long table, when you have done enough.",
                     npc="npc/maren-at-table", told=beat("opens", "The party sits down to supper.")), *rest],
                "first-lamp", opens=beat("opens", "Supper is whenever the party likes."),
                after_each={"sit-down": [
                    flag("feast-begun"), {"type": "enter-mode", "mode": "mode/at-the-table"}, leave("maren-at-table"),
                    *(leave(h) for h in ("tove", "hanne", "torvald", "brann", "brann-belted", "sigurd")), *turn.supper()], **each}),
            quest("the-turn", 2, "Pull the cord, and get off the table.", [
                task("when", "pull-the-cord", "square", "Use the lamp cord", "It hangs down right over your head.",
                     condition="condition/cord-pulled", needs=["tied"],
                     told=beat("survives", "The lamp comes down, the ropes burn through, and the party is loose."))],
                "the-feast", opens=beat("learns", "The whole town means to serve the party for dinner."),
                done=[run("day/free"), spawn("maren-at-table"), *night.begins()])],
        "people": [
            person("maren-at-table", "Maren", at("maren-seat"),
                   ("the harbour mistress, who keeps the guest list", "seat every guest for supper",
                    "brisk, kind, always counting heads"), {
                "the-lamps": [stands(at("maren-seat"), "laying the long table", "maren-table")],
                "the-feast": [stands(at("maren-seat"), "laying the long table", "maren-table")],
                "the-turn": GONE,  # she is there at its end; the cat's quests, next in the list, open by day
                "the-cats-nap": [stands(at("maren-seat"), "laying the long table", "maren-table")],
                "the-street": [stands(at("maren-seat"), "sitting by with her guest list; nobody can fight her",
                                    ["Don't mind me, dear."])]}, "hedda", "slim", later=True),
            helper("tove", "Tove", at("node-street-3", 2, 0, 0), "winding lamp cord",
                   ("the lamplighter", "see every lamp lit by dark", "cheerful, out of breath"), "sanna", "slim"),
            helper("hanne", "Hanne", at("node-street-5", 1, 0, 0), "leaning on a barrel, laughing",
                   ("the ferryman's widow, strong as a horse", "get the drink up the hill", "laughs at everything"),
                   "elin", "slim"),
            helper("torvald", "Torvald", at("node-smithy"), "holding a blade up to the light",
                   ("the smith", "a good show of old iron", "soft-spoken, proud of an edge"), "torvald"),
            # two bodies of one man: he is looking for the rope, and then he is wearing it
            person("brann", "Brann", at("node-cathedral", 2, 0, 0), BRANN, {
                "ashore": [stands(at("node-cathedral", 2, 0, 0), "looking for a bell rope", "brann-day")], "the-rope": GONE}, "vidar"),
            person("brann-belted", "Brann", at("node-cathedral", 2, 0, 0), BRANN, {
                       "the-rope": [stands(at("node-cathedral", 2, 0, 0), "looking for a bell rope, wearing one", "brann-belt")],
                       "the-turn": GONE}, "vidar", later=True),
            helper("sigurd", "Sigurd", at("node-bakery"), "cooking for fifty",
                   ("the cook", "see everybody eat", "\"Have some more!\""), "oskar")],
        "dialogues": [
            talk("maren-at-table",
                 node("maren-table", "Sit, sit, whenever you're ready. Unless there's something you'd still like to finish? "
                      "There are lamps, and barrels, and the guest of honour isn't here yet.",
                      option("We're ready for supper.", "sit-down", "Supper begins, and the day's errands are over."),
                      option("Who is the guest of honour?", next="maren-guest")),
                 node("maren-guest", "Oh, you'll see! Comes in every year, on the tide. Never misses. Have you met everyone?")),
            talk("tove", node("tove-day", "Lamps, all the way down to the water! There's a winch at every one. Wind, and up it goes.",
                              option("We'll hang them.", "ask-tove"))),
            talk("hanne", node("hanne-day", "Barrels! Ha! I heave, you wedge. No, you heave, and you wedge, and I laugh.",
                               option("We'll roll them.", "ask-hanne"))),
            talk("torvald",
                 node("torvald-day", "Four old things for the rack in the square. Lay one on the stone, wait till it sings, "
                      "and have it off before it stops.", option("We'll sharpen them.", "ask-torvald"),
                      option("Whose are they?", next="torvald-whose")),
                 node("torvald-whose", "Some earlier guests left them. Lovely people.")),
            talk("brann", node("brann-day", "The bell's lost its rope. It's at the chandler's, down the hill on the left. No, the right.",
                               option("We'll fetch it.", "ask-brann"))),
            talk("brann-belted", node("brann-belt", "Any luck? Did you try on the right? Funny thing, a rope. You never know what you've got "
                                      "till it's holding your trousers up.", option("Brann. Your belt.", "ask-for-the-rope", next="brann-oh")),
                 node("brann-oh", "...Ah. That rope. Turn round a moment. There. Don't tell Maren.")),
            talk("sigurd",
                 node("sigurd-day", "Chicken, turnips, pumpkin cakes! Cook them here, carry them up to the long table. Have some more!",
                      option("We'll do it.", "ask-sigurd"), option("Is there any fish?", next="sigurd-fish")),
                 node("sigurd-fish", "Fish? ...Have some more!"))],
        "conditions": [{"id": "condition/" + f, "subject": "party", "test": [flag_set(f)]} for f in ("cord-tried", "cord-pulled")]
        + [blades["condition"], *evening["conditions"]],
        "triggers": [lamp["trigger"], *blades["triggers"]],
        "plays": [blades["play"]],
        "actors": faces.actors("table"),
        "assemblies": [{"id": "assembly/" + n, "rig": "rig/%s-%s" % (NAME, rig), "at": where, "facing": "south", "initial": first,
                        "seen_from": 160 if n == "beam" else 96} for n, (where, rig, first) in STATIONS.items()],
        # From the first bite until the ropes burn, nothing else in the town can be done. To the proofs this also says
        # that whatever closes with the day is done before supper: a quest that enters a mode is walked last of its peers.
        "modes": [{"id": "mode/at-the-table", "keeps": ["quest/the-turn"]}],
        "shops": [night.guest_list("first-fire", "list-square", ["first-fire-lit"])]}


STANDS = [built(n) for n in STATIONS]  # what the first beat sets standing in the town
