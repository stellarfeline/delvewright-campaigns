"""The day: the first lamp, the six errands, and sitting down to supper. Supper itself and what follows is `turn.py`.

Every errand is a thing the hands do, and leaves what it did standing in the town, and a flag for the night. The lamps and
the casks are assemblies the night can use: `assembly/lamp-1..5` (`hang`, `fall`), `assembly/cask-1..6` (`rest`)."""
import devices
import endings
import faces
import night
import rigs
import table
import turn
from acts import *
from dsl import *
from marks import CASKS, LAMPS

# An errand can be done until supper is served.
BY_DAY = dict(forbids=["feast-begun"])
MAREN = ("the harbour mistress, who keeps the guest list", "seat every guest for supper", "brisk, kind, always counting heads")
BRANN = ("the bell-ringer", "one good ring tonight", "gives directions, all wrong")
STATIONS = {  # an assembly's own mark, and the clip it stands in from the start
    **{"lamp-%d" % n: (spot("lamp-%d" % n), "lamp", "rest") for n in LAMPS},
    "lamp-table": (spot("table", 2, 0, 0), "lamp", "rest"),
    **{"cask-%d" % n: (spot("cask-%d" % n), "cask-%d" % n, "foot") for n in CASKS},
    **{"dish-" + d: (spot("table", 4 + 3 * k, 0, 0), "dish-" + d, "gone") for k, d in enumerate(("chicken", "stew", "cakes"))},
    "lever": (spot("shoulder-2"), "lever", "rest"),
    "beam": (spot("lamp-room"), "beam", "gone")}


def helper(id, name, where, doing, persona, finished, texture, model="wide", more=()):
    """A townsperson by day. `finished`: the flag their errand leaves, and what they say from then on: nobody asks twice. By night they are among the monsters, and `night.py` has them."""
    done, words = finished
    return person(id, name, where, persona, {"ashore": [stands(where, doing, id + "-day", forbids=[done, *(f for f, _ in more)]), *(stands(where, doing, n, [f], [done]) for f, n in more), stands(where, "done with it", [words], [done])],
                                             "the-turn": GONE}, texture, model)


def errand(id, goal, tasks, flagged, after_each=None, armed=None, done=()):
    """An optional errand, and the flag it leaves for the night. One thing after another. It is open from the landing on, and in the
    book once the party has taken it up: its first step has no title."""
    for before, t in zip(tasks, tasks[1:]):
        t.setdefault("after", [before["id"]])
    return quest(id, 1, goal, tasks, armed, optional=True, done=[flag(flagged)] if flagged else done, opens=beat("opens", goal),
                 after_each=after_each)


def ask(id, name, node):
    return task("talk-to", "ask-" + id, node, npc="npc/" + id, look=HIDDEN,
                told=beat("learns", name + " says what wants doing."), **BY_DAY)


def use(id, node, anchor, block, title, hint, done, told, waits="Not just now.", item=None, needs_it=None, needs=(), look=SHOWN, release=False):
    own = {"requires_item": "minecraft:" + item, "takes_item": True} if item else {"release": True} if release else {}
    answers = {"not_yet": waits, **({} if release else {"done": done}), **({"missing_item": needs_it} if item else {})}
    return task("interact", id, node, title, hint, anchor="anchor/" + anchor, prop=prop(block), answers=answers,
                told=beat("opens", told), needs=needs, look=look, **own, **BY_DAY)


def hands(item, name, looks=None):
    c = {"components": {"minecraft:item_model": "minecraft:" + looks}} if looks else {}
    return {"type": "give-item", "item": "minecraft:" + item, "name": name, **c}


# What an errand has the party carry: (thing, name, looks). Thrown away or lost, it comes back, or its device could never be made.
CARRIED = {"rope": ("lead", "The Bell Rope", None), "chicken": ("bone", "Roast Chicken", "cooked_chicken"), "stew": ("bowl", "Turnip Stew", "beetroot_soup"),
           "cakes": ("paper", "Pumpkin Cakes", "pumpkin_pie"), "oil": ("bucket", "The Oil Can", "lava_bucket")}


def takes(k):
    return [hands(*CARRIED[k]), run("day/carry/%s_out" % k)]


def lays(k):
    return run("day/carry/%s_in" % k)


def carry():
    """Nobody has it, and it lies nowhere about: it is in somebody's hands again."""
    conditions, triggers = [], []
    folder = os.path.join(CAMPAIGN, "content", "function", "day", "carry")
    os.makedirs(folder, exist_ok=True)
    for k, (item, _, _) in CARRIED.items():
        for name, n in (("out", 1), ("in", 0)):
            with open(os.path.join(folder, "%s_%s.mcfunction" % (k, name)), "w") as f:
                f.write("scoreboard objectives add ht_day dummy\nscoreboard players set carry-%s ht_day %d\n" % (k, n))
        conditions.append({"id": "condition/lost-" + k, "subject": "party", "test": [
            "if score carry-%s ht_day matches 1" % k, "if entity @a[gamemode=adventure]",
            *("unless items entity @a %s minecraft:%s" % (slot, item) for slot in ("container.*", "weapon.offhand", "player.cursor")),
            'unless entity @e[type=minecraft:item,nbt={Item:{id:"minecraft:%s"}}]' % item]})
        triggers.append({"id": "trigger/lost-" + k, "on": {"on": "when", "condition": "condition/lost-" + k}, "once": False,
                         **gate(forbids=["feast-begun"]), "effects": [hands(*CARRIED[k]), say("Somebody found it lying about.", "actionbar")]})
    return conditions, triggers


# --- the first lamp ---------------------------------------------------------------

def rise(lamp, at, pitch=0.0):
    """A lamp goes up on its winch, a click at a time, and lights."""
    return [(0, [clip(lamp, "rise")])] + [
        (5 * k, [sound("block.chain.place", at, 1.4, 0.7 + 0.05 * k + pitch)]) for k in range(8)] + [
        (rigs.RISE, [clip(lamp, "hang"), sound("item.flintandsteel.use", at, 1.2, 1.0)])]


def first_lamp():
    up = steps(*rise("lamp-table", "table"), (rigs.RISE, [run("day/lamps/lit_table")]),
               (rigs.RISE + 10, [flag("cord-hangs"), say("Maren: Lovely! Now give that cord a tug. We always test it.")]))
    # let go by its cord, and wound up again: what saves the party at night, done once for a joke
    drops = steps((0, [flag("cord-tugged"), clip("lamp-table", "fall"), run("day/lamps/out_table"), sound("block.chain.break", "table", 1.6, 0.8)]),
                  (rigs.FALL, [sound("block.glass.break", "table", 1.8, 0.7), sound("entity.generic.explode", "table", 0.8, 1.4),
                               puff("flame", ("table", 2, 0, 0), 60, (1.0, 0.3, 0.6), 0.03), puff("lava", ("table", 2, 0, 0), 8, (0.8, 0.2, 0.5))]),
                  (30, [say("Maren: There! One tug and down it comes. That's a lamp hung properly.")]),
                  (60, [clip("lamp-table", "rest"), sound("block.fire.extinguish", "table", 0.8, 1.2)]),
                  *[(80 + t, e) for t, e in rise("lamp-table", "table")], (80 + rigs.RISE, [run("day/lamps/lit_table")]),
                  (84, [say("Maren: And up it goes again. That's all I need! But half the town could use a hand: a lamplighter called Tove, "
                           "Hanne with her barrels, Torvald the smith, Brann the bell-ringer, Sigurd the cook. Help whoever you like. Supper is when you say so.")]),
                  (90, [flag("cord-tried")]))
    return {
        "quest": quest("first-lamp", 1, "Hang the lamp over the long table.", [
            task("interact", "hang-the-first-lamp", "square", "Use the winch", "At the top of the main street, on the square, beside the long table.",
                 anchor="anchor/table-winch", prop=prop("grindstone[face=floor,facing=west]"),
                 answers={"not_yet": "The winch of the lamp over the long table.", "done": "The lamp is up."},
                 told=beat("opens", "A lamp hangs over the long table, tied off by the party.")),
            task("when", "try-the-cord", "square", "Use the lamp cord", "It hangs over the middle of the long table.",
                 condition="condition/cord-tried", where={"anchor": "anchor/table-cord"}, after=["obj/hang-the-first-lamp"],
                 told=beat("learns", "One pull of its cord brings the lamp down."))],
            "ashore", done=[flag("lamp-hung")], opens=beat("opens", "There is a lamp to hang."),
            after_each={"hang-the-first-lamp": [up]}),
        "trigger": {"id": "trigger/cord", "at": "anchor/table-cord", "on": {"on": "use"}, "once": False,
                    "prop": prop("iron_chain[axis=y,waterlogged=false]"), **gate(["cord-hangs"], endings.WAYS),
                    "answers": {"not_yet": "The cord of the lamp over the long table."}, "highlight": {"within": 6},
                    "effects": [when(drops, forbids=["cord-tugged"]), when(turn.pulled(), ["tied"], ["cord-struck"])]}}


# --- the street lamps: a winch at every lamp, and the tune they make going up -------------

TUNE = {1: 0.6, 2: 0.67, 3: 0.75, 4: 0.9, 5: 1.0}


def street_lamps():
    places = {1: "quay", 2: "quay", 3: "street-8", 4: "street-6", 5: "street-5"}
    order = [5, 4, 3, 2, 1]  # down to the water, as Tove says
    tasks = [ask("tove", "Tove", "street-3")]
    each = {}
    for k, n in enumerate(order):
        tasks.append(use("raise-lamp-%d" % n, places[n], "winch-%d" % n, "grindstone[face=floor,facing=south]",
                         "Use the lamp winches" if not k else "Use the next lamp winch",
                         "Five of them, one at every lamp, down the main street to the quay.", "This lamp is up.", "A street lamp goes up.",
                         "The winch of a street lamp."))
        at = "lamp-%d" % n
        each["raise-lamp-%d" % n] = [devices.up("lamp-%d" % n), steps(
            *rise("lamp-%d" % n, at, 0.05 * k), (rigs.RISE, [run("day/lamps/lit_%d" % n), sound("block.note_block.bell", at, 2.0, TUNE[n] * 1.2),
                                                             puff("end_rod", ("lamp-%d" % n, 0, 4, 0), 20, (0.6, 0.6, 0.6), 0.05)]))]
    q = errand("the-lamps", "Hang the street lamps with Tove.", tasks, "lamps-hung", each)
    q["quest"]["on_complete"].append(steps((50, [say("Tove: All five! Now nobody can miss the way up, not even from the sea!")])))
    return q


# --- the barrels: hauled up on a rope by a winch, wedged at the top -------------------------
# A barrel climbs only because it is driven: the winch at the foot turns, its rope runs over the block on the post at the top and down to
# the barrel (`rigs.cask`). What a wedge is for is to stop it coming down again; at night, pulled, it lets it.

def barrels():
    roll = lambda n, t0: [(t0, [clip("cask-%d" % n, "up")])] + [
        (t0 + t, [sound("block.wood.step", "cask-%d" % n, 1.6, 0.6)]) for t in range(0, rigs.TICKS[n]["up"], 6)]
    creak = lambda n, t0, at: [(t0 + t, [sound("block.chain.place", at, 1.4, 0.6)]) for t in range(0, rigs.TICKS[n]["up"], 5)]  # the winch that hauls it
    in_place = lambda n, t: (t, [clip("cask-%d" % n, "rest"), devices.wedge(n), sound("block.barrel.close", "cask-%d" % n, 1.6, 0.6)])
    first, second = rigs.TICKS[2]["up"], rigs.TICKS[5]
    rocks = second["up"] + 24
    each = {
        "heave-1": [steps(*roll(2, 0), *creak(2, 0, "heave-1"), (first, [clip("cask-2", "teeter"), flag("cask-rocks"), say("Hanne: It won't stay! Up you go, get the wedge in!")]))],
        "wedge-1": [{"type": "set-block", "anchor": "anchor/wedge-day-1", "block": "minecraft:air"}, devices.up("casks-low"), steps(in_place(2, 0), *roll(1, 16), in_place(1, 16 + rigs.TICKS[1]["up"]), *roll(3, 44), in_place(3, 44 + rigs.TICKS[3]["up"]),
                          (20, [say("Hanne: Ha! See that? The other two go up after it, like geese.")]))],
        "heave-2": [steps(*roll(5, 0), *creak(5, 0, "heave-2"), (second["up"], [clip("cask-5", "teeter")]), (second["up"] + 12, [say("Hanne: Wedge! Wedge! ...Too late. Mind your toes!")]),
                          (rocks, [clip("cask-5", "slip")]), (rocks + second["slip"], [clip("cask-5", "foot"), sound("block.barrel.close", "heave-2", 2.0, 0.5),
                                                                                       flag("cask-slipped"), say("Hanne: Hahaha! Again, again! There's a pole. Put your shoulder to it this time!")]))],
        "shoulder-2": [clip("lever", "heave"), steps(*roll(5, 0), *creak(5, 0, "heave-2"), (second["up"], [clip("cask-5", "teeter"), flag("cask-rocks-again")]))],
        "wedge-2": [{"type": "set-block", "anchor": "anchor/wedge-day-2", "block": "minecraft:air"}, devices.up("casks-high"), steps(in_place(5, 0), *roll(4, 16), in_place(4, 16 + rigs.TICKS[4]["up"]), *roll(6, 44), in_place(6, 44 + rigs.TICKS[6]["up"]),
                          (20, [say("Hanne: And there they stay! Unless somebody pulls a wedge out. Don't you dare! Hahaha!")]))]}
    board = "spruce_trapdoor[facing=south,half=bottom,open=false,powered=false,waterlogged=false]"  # the wedge as it lies ready: it is gone once it is in
    winch = "grindstone[face=floor,facing=east]"
    q = errand("the-barrels", "Roll the barrels up the hill with Hanne.", [
        ask("hanne", "Hanne", "street-5"),
        use("heave-1", "street-5", "heave-1", winch, "Use the winch by Hanne", "It hauls the first barrel up the steps on its rope.",
            "These barrels have gone up.", "The first cask goes up the hill.", "The winch of Hanne's barrels."),
        use("wedge-1", "street-4", "wedge-day-1", board, "Use the wedge up at the top", "At the top of the steps, under the barrel.", "Wedged tight.",
            "Three casks stand wedged.", "A wedge. There is nothing for it to hold yet.", needs=["cask-rocks"], release=True),
        use("heave-2", "street-2", "heave-2", winch, "Use the winch of the next barrels", "Further up the main street, at the foot of the next steps.",
            "These barrels have gone up.", "The next cask goes up, and comes down again.", "The winch of three more barrels."),
        use("shoulder-2", "street-2", "shoulder-2", "barrier[waterlogged=false]", "Use the pole to heave it up", "At the foot of the steps, under the barrel.",
            "These barrels have gone up.", "Up it goes a second time.", "A pole for heaving barrels.", needs=["cask-slipped"]),
        use("wedge-2", "street-1", "wedge-day-2", board, "Use the wedge up at the top", "At the top of the steps, under the barrel.", "Wedged tight.",
            "Six casks stand at the top of the street.", "A wedge. There is nothing for it to hold yet.", needs=["cask-rocks-again"], release=True)],
        "barrels-up", each)
    return q


# --- the blades: a stone, and an ear -------------------------------------------------------

def weapons():
    # A press the engine boxes cannot be an act of a play, and a grindstone's own use opens a screen: the treadle beside it
    # is a button, pressed as it stands, and does the same. Either answers the party; the play works the treadle.
    turning = {"on": {"on": "use"}, "once": False, "audience": "presser", "answers": {"not_yet": "Torvald's grindstone."}, "effects": [dict(run("day/whet/press"), audience="actor")],
               **gate(["stone-turning"], ["blades-sharp", "feast-begun"])}
    # No item is named: a function hands them out, and what a play names is the story's own to give.
    presses = [s for _ in range(4) for s in ({"do": "use-block", "at": "anchor/treadle"}, {"do": "wait", "ticks": 52}, {"do": "use-block", "at": "anchor/treadle"}, {"do": "wait", "ticks": 14})]
    return {
        "quest": errand("the-weapons", "Sharpen the old weapons with Torvald.", [
            ask("torvald", "Torvald", "smithy"),
            task("when", "sharpen-the-weapons", "smithy", "Use the grindstone", "Lay one of the old blades on. Take it off while it sings. There are four.",
                 condition="condition/four-edges", where={"anchor": "anchor/forge-anvil"}, told=beat("opens", "The old weapons are sharp."), **BY_DAY),
            task("talk-to", "hand-them-back", "smithy", "Give the blades back to Torvald", "He is there in the smithy, waiting to see them.", npc="npc/torvald",
                 told=beat("opens", "Torvald has his weapons back."), **BY_DAY)],
            "weapons-sharp", {"ask-torvald": [run("day/whet/out"), flag("stone-turning")], "sharpen-the-weapons": [flag("blades-sharp")], "hand-them-back": [
                run("day/whet/back"), run("day/whet/racked"), say("Torvald: Look at that. You could shave a cloud. I'll set them out on the rack in the square.")]}),
        "condition": {"id": "condition/four-edges", "subject": "party", "test": ["if score blades ht_day matches 4.."],
                      "note": "Counted by content/function/day/whet: a blade taken off the stone while it sings."},
        "triggers": [{"id": "trigger/grindstone", "at": "anchor/forge-anvil", "highlight": {"within": 6},
                      "prop": prop("grindstone[face=floor,facing=west]"), **turning},
                     {"id": "trigger/treadle", "at": "anchor/treadle", "prop": prop("polished_blackstone_button[face=floor,facing=east]"), **turning}],
        "play": {"id": "play/four-edges", "given": gate(["stone-turning"], ["blades-sharp", "feast-begun"]), "steps": presses,
                 "then": {"condition": "condition/four-edges"}, "within": 40,
                 "note": "Four times: a blade on the stone, taken off while it sings (40 to 79 ticks after)."}}


# --- the bell: a rope that is not where Brann says ---------------------------------------------

def bell():
    mended = [lays("rope"), run("day/bell/rope"), devices.up("bell"), steps(
        (0, [sound("item.lead.tied", "bell-rope", 1.5, 0.8)]),
        (20, [say("Brann: Stand back. No, forward. There. Now... LISTEN.")]),
        (50, [sound("block.bell.use", "bell-rope", 4.0, 0.6)]), (53, [sound("block.bell.resonate", "bell-rope", 4.0, 0.7)]),
        (90, [sound("block.bell.use", "bell-rope", 4.0, 0.6)]),
        (110, [say("All down the street, people stop, look up at the tower and smile.")]),
        (150, [say("Brann: One ring for dinner, one when it's over. Never the other way round!")]))]
    return [errand("the-bell", "Find the bell a rope, with Brann.", [
        ask("brann", "Brann", "cathedral"),
        use("rope-locker", "chandler", "rope-locker", "beehive[facing=north,honey_level=0]", "Use the rope locker",
            "At the ship's chandler, half way down the main street. Brann says you can't miss it.", "Nothing in it but the note.", "The rope is not at the chandler's.", "The chandler's rope locker."),
        use("rain-barrel", "street-2", "rain-barrel", "water_cauldron[level=3]", "Use the rain barrel",
            "On the main street, near the top of the hill.", "Nothing in it but rain.", "The rope is not in the rain barrel.", "A rain barrel.")], None, {
            "rope-locker": [say("No rope. A note: \"Lent to the weaver, who left it in the rain barrel. Brann.\"")],
            "rain-barrel": [say("No rope. A very wet note: \"Got it back. Wearing it. Brann.\"")]},
            done=[leave("brann"), spawn("brann-belted")]),
        errand("the-rope", "Mend the bell with Brann.", [
        task("talk-to", "ask-for-the-rope", "cathedral", "Talk to Brann again", "He is still by the cathedral.", npc="npc/brann-belted",
             told=beat("gains", "Brann is wearing the bell rope."), **BY_DAY),
        use("mend-the-bell", "cathedral", "bell-rope", "iron_chain[axis=y,waterlogged=false]", "Use the rope to mend the bell",
            "Hold the bell rope, and tie it to the chain at the foot of the bell tower.", "The bell is mended.", "The bell is mended, and rings.", "A short end of chain. The rope that goes on it is missing.",
            "lead", "Hold the bell rope in your hand to tie it on.")],
        "bell-mended", {
            "ask-for-the-rope": takes("rope"), "mend-the-bell": mended}, armed="the-bell")]


# --- the dishes: cook one, carry it up, and back for the next --------------------------------------

def dishes():
    def cook(id, anchor, block, title, hint, told):
        return use("cook-" + id, "bakery", anchor, block, title, hint, "This dish is done.", told, "It smells very good.")

    def lay(id, mat, item, what, look=SHOWN):
        return use("lay-" + id, "square", mat, "white_carpet", "Use the mat on the long table", "Hold the dish, and carry it to the square.",
                   "It looks very good here.", "%s stands on the long table." % what, "The long table. There is room on it for more.", item, "Hold the dish in your hand to set it down.", look=look)

    smell = lambda a: [sound("block.smoker.smoke", a, 1.5, 1.0), puff("campfire_cosy_smoke", a, 6, (0.2, 0.3, 0.2), 0.01)]
    # a mat is laid for the dish that is on its way, and never for two at a time
    mat = lambda n: {"type": "set-block", "anchor": "anchor/mat-%d" % n, "block": "minecraft:white_carpet"}
    down = lambda d: [lays(d), clip("dish-" + d, "rest"), sound("block.decorated_pot.place", "table", 1.4, 1.1)]
    return errand("the-dishes", "Cook the side dishes with Sigurd.", [
        ask("sigurd", "Sigurd", "bakery"),
        cook("chicken", "bakery-counter", "decorated_pot[cracked=false,facing=south,waterlogged=false]", "Use the roasting pot", "On the counter, in the bakery.", "The chicken is roasted."),
        lay("chicken", "mat-1", "bone", "The chicken"),
        cook("stew", "cook-stew", "water_cauldron[level=3]", "Use the stew pot", "In the bakery, by the window.", "The turnips are stewed."),
        lay("stew", "mat-2", "bowl", "The stew"),
        cook("cakes", "cook-cakes", "carved_pumpkin[facing=east]", "Use the pumpkin", "In the bakery too.", "The cakes are iced."),
        lay("cakes", "mat-3", "paper", "The heap of cakes")],
        "dishes-cooked", {
            "cook-chicken": [mat(1), *takes("chicken"), *smell("bakery-counter"), say("Sigurd: Golden! That one is for the table. ...Oh, go on. Have a leg!")],
            "lay-chicken": down("chicken"),
            "cook-stew": [mat(2), *takes("stew"), *smell("cook-stew"), say("Sigurd: Turnips! They'll put some flesh on you.")],
            "lay-stew": down("stew"),
            "cook-cakes": [mat(3), *takes("cakes"), *smell("cook-cakes"), say("Sigurd: And cakes! Is that all you're having? You're skin and bone!")],
            "lay-cakes": down("cakes") + [devices.up("dish"), say("Sigurd: Beautiful! Me? No, no, I'm saving room.")]})


# --- the oil: up three hundred steps with a can ------------------------------------------------------

def oil():
    lit = [clip("beam", "turn"), sound("block.iron_door.open", "lens", 1.5, 0.6), sound("block.beacon.activate", "lens", 3.0, 0.8), steps(
        (30, [say("The light sweeps over the roofs, over the harbour, and out to sea.")]))]
    return errand("the-oil", "Carry oil up to the lighthouse.", [
        use("take-the-oil", "quay", "oil-can", "decorated_pot[cracked=false,facing=south,waterlogged=false]", None, None, "The oil has gone to the lighthouse.", "The party takes the lighthouse's oil.", "Oil for the lighthouse.", look=HIDDEN),
        use("fill-the-lighthouse", "lighthouse", "lamp-room", "lantern[hanging=false,waterlogged=false]", "Use the oil can on the great lamp",
            "Hold the oil can. The lamp is at the very top of the lighthouse.", "The lamp is full.", "The lighthouse lamp is filled.", "The great lamp. There is no oil in it.", "bucket", "Hold the oil can in your hand to fill it."),
        use("turn-the-lens", "lighthouse", "lens", "grindstone[face=floor,facing=east]", "Use the lens crank", "Beside the lamp.",
            "Round and round it goes.", "The lighthouse shines out to sea.", "The crank that turns the lens.")],
        "oil-carried", {"take-the-oil": [*takes("oil"), sound("item.bucket.fill", "oil-can", 1.0, 0.8), say("The label says: \"For the lighthouse. My knees are bad. Thank you.\"")],
                        "fill-the-lighthouse": [lays("oil"), sound("item.bucket.empty_lava", "lamp-room", 1.2, 1.0), puff("flame", ("lamp-room", 0, 1, 0), 30, (0.3, 0.3, 0.3), 0.02)],
                        "turn-the-lens": [devices.up("oil"), *lit]})


def part():
    lamp, blades, evening = first_lamp(), weapons(), turn.part()
    rest, each = turn.tasks()
    lost, back = carry()
    return {
        "quests": [
            lamp["quest"], street_lamps(), barrels(), blades["quest"], *bell(), dishes(), oil(),
            quest("the-feast", 1, "Sit down to supper.", [
                task("talk-to", "sit-down", "square", "Talk to Maren", "At the long table, whenever you like. Supper ends the day: what isn't done by then stays undone.",
                     npc="npc/maren-at-table", told=beat("opens", "The party sits down to supper.")), *rest],
                "first-lamp", opens=beat("opens", "Supper is whenever the party likes."),
                after_each={"sit-down": [
                    flag("feast-begun"), {"type": "enter-mode", "mode": "mode/at-the-table"}, leave("maren-at-table"),
                    *(leave(h) for h in ("tove", "hanne", "torvald", "brann", "brann-belted", "sigurd")), *turn.supper()], **each}),
            quest("the-turn", 2, "Pull the cord, and get off the table.", [
                task("when", "pull-the-cord", "square", "Use the lamp cord", "It hangs down right over your head.",
                     condition="condition/cord-pulled", where={"anchor": "anchor/table-cord"}, needs=["tied"],
                     told=beat("survives", "The lamp comes down, the ropes burn through, and the party is loose."))],
                "the-feast", opens=beat("learns", "The whole town means to serve the party for dinner."),
                done=[table.FREE, run("day/face-out"), *night.begins()])],
        "people": [
            person("maren-at-table", "Maren", at("maren-seat"),
                   MAREN, {
                "first-lamp": [stands(at("maren-seat"), "laying the long table", ["The winch is right there, by the table. Round it goes, until the lamp's all the way up."], forbids=["cord-hangs"]),
                               stands(at("maren-seat"), "laying the long table", ["Go on, give that cord a tug. We always test it."], ["cord-hangs"])],
                "the-feast": [stands(at("maren-seat"), "laying the long table", "maren-table")],
                "the-turn": GONE}, "hedda", "slim", later=True),
            helper("tove", "Tove", at("node-street-3", 2, 0, 0), "winding lamp cord",
                   ("the lamplighter", "see every lamp lit by dark", "cheerful, out of breath"),
                   ("lamps-hung", "All five! Now nobody can miss the way up, not even from the sea!"), "sanna", "slim"),
            helper("hanne", "Hanne", at("node-street-5", 1, 0, 0), "leaning on a barrel, laughing",
                   ("the ferryman's widow, strong as a horse", "get the drink up the hill", "laughs at everything"),
                   ("barrels-up", "And there they stay! Unless somebody pulls a wedge out. Don't you dare! Hahaha!"),
                   "elin", "slim"),
            helper("torvald", "Torvald", at("node-smithy"), "holding a blade up to the light",
                   ("the smith", "a good show of old iron", "soft-spoken, proud of an edge"),
                   ("weapons-sharp", "They're on the rack in the square, edges out. Mind your sleeves."), "torvald", more=[("blades-sharp", "torvald-back")]),
            # two bodies of one man: he is looking for the rope, and then he is wearing it
            person("brann", "Brann", at("node-cathedral", 2, 0, 0), BRANN, {
                "ashore": [stands(at("node-cathedral", 2, 0, 0), "looking for a bell rope", "brann-day")], "the-rope": GONE}, "vidar"),
            person("brann-belted", "Brann", at("node-cathedral", 2, 0, 0), BRANN, {
                       "the-rope": [stands(at("node-cathedral", 2, 0, 0), "looking for a bell rope, wearing one", "brann-belt", forbids=["bell-mended"]),
                                    stands(at("node-cathedral", 2, 0, 0), "listening to it", ["One ring for dinner, one when it's over. Never the other way round!"], ["bell-mended"])],
                       "the-turn": GONE}, "vidar", later=True),
            helper("sigurd", "Sigurd", at("node-bakery"), "cooking for fifty",
                   ("the cook", "see everybody eat", "\"Have some more!\""),
                   ("dishes-cooked", "Me? No, no, I'm saving room."), "oskar")],
        "dialogues": [
            talk("maren-at-table",
                 node("maren-table", "Sit down whenever you're ready! If there's something you'd still like to finish, off you go, I'll keep your "
                      "places. We have a guest of honour tonight, you know.",
                      option("We're ready for supper.", next="maren-supper"), option("Where do I find everybody?", next="maren-list"),
                      option("A guest of honour?", next="maren-guest")),
                 node("maren-supper", "All here? Then hear me first. Once we sit down, the day is over, and whatever isn't done by then stays undone.",
                      asked(option("Let's eat.", "sit-down", "Once supper begins, the errands are over."), "supper"), option("Not yet.")),
                 node("maren-list", "Sigurd is in the bakery, just below the square. Tove is further down the street, under her lamps. Half way down is the "
                      "smithy: Torvald inside, Hanne outside with her barrels. Brann is at the cathedral. And the lighthouse has its oil can standing on the quay, by the wall."),
                 node("maren-guest", "Oh, look at you, blushing! Every year they ask, and every year they blush.")),
            talk("tove", node("tove-day", "Are you the helpers? Oh, good! Five lamps, all the way down to the water! There's a "
                              "winch at every one. You wind, up it goes, and on to the next. I've only got the two legs!",
                              option("Leave them to us.", "ask-tove"))),
            talk("hanne", node("hanne-day", "Ha! Arms, at last! These barrels are going up the hill. I heave, you wedge. No! You heave, "
                               "you wedge, and I'll do the laughing!",
                               option("We'll get them up there.", "ask-hanne"))),
            talk("torvald",
                 node("torvald-back", "All four? Give them here, let me see.", option("Here they are.", "hand-them-back"), option("One moment.")),
                 node("torvald-day", "Come in. Four old weapons, for the rack in the square. Lay one on the stone, and then "
                      "just listen. A good edge sings when it's ready. Take it off then. Don't be greedy.", option("We'll grind them.", "ask-torvald"),
                      option("Whose are they?", next="torvald-whose")),
                 node("torvald-whose", "Some earlier guests left them. Lovely people.")),
            talk("brann", node("brann-day", "Did you hear the bell? No! Nobody did! It's lost its rope. I'll have left it at the ship's chandler. Down the hill, on "
                               "the left. No, the right. You can't miss it!",
                               option("We'll go and look.", "ask-brann"))),
            talk("brann-belted", node("brann-belt", "Any luck? Did you look on the right? ...Why is everybody staring at my trousers?", option("Brann. Your belt.", "ask-for-the-rope", next="brann-oh")),
                 node("brann-oh", "...Ah. THAT rope. Turn round. All of you, turn round! ...There. Not a word to Maren.")),
            talk("sigurd",
                 node("sigurd-day", "Here, taste this! Chicken, stewed turnips, pumpkin cakes: cook them here with me, and carry "
                      "them up to the long table. What, one bite? Have some more!",
                      option("We'll cook.", "ask-sigurd"), option("Is there any fish?", next="sigurd-fish")),
                 node("sigurd-fish", "Fish? ...Have some more!"))],
        "conditions": [{"id": "condition/" + f, "subject": "party", "test": [flag_set(f)]} for f in ("cord-tried", "cord-pulled")]
        + [blades["condition"], *lost, *evening["conditions"]],
        "triggers": [lamp["trigger"], *blades["triggers"], *back,
                     # what the day will move is set out as the party lands, up in the square and down the street
                     {"id": "trigger/the-day-is-set-out", "at": "anchor/node-quay", "on": {"on": "approach", "range": 12}, "once": True, "effects": STANDS}],
        "plays": [blades["play"]],
        "confirms": [confirm("supper", "Is everybody ready to sit down to supper?", "Let's eat!", "Not yet.")],
        "actors": faces.actors("table"),
        "assemblies": [{"id": "assembly/" + n, "rig": "rig/%s-%s" % (NAME, rig), "at": where, "facing": "south", "initial": first,
                        "seen_from": 160 if n == "beam" else 96} for n, (where, rig, first) in STATIONS.items()],
        # From the first bite until the ropes burn, nothing else in the town can be done. To the proofs this also says
        # that whatever closes with the day is done before supper: a quest that enters a mode is walked last of its peers.
        "modes": [{"id": "mode/at-the-table", "keeps": ["quest/the-turn"]}],
        "shops": [night.guest_list("first-fire", "list-square", ["first-fire-lit"])]}


STANDS = [*(built(n) for n in STATIONS), *(devices.no_wedge(n) for n in CASKS),
          *({"type": "set-block", "anchor": "anchor/mat-%d" % n, "block": "minecraft:air"} for n in (1, 2, 3))]
