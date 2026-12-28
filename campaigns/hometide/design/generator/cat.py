"""The cat. Nothing announces her line, points at it, or remarks on its absence: every objective here is hidden, has no title
and leaves only flags, and no name floats over her. She is a cat: she sits where she likes, walks off when she has had enough
and is somewhere else when you turn round. What finishes her line is `cat-hair`; `catscene/` is what comes of it.

What she is after is `kelda-wants`, a score of `content/function/day/kelda/`: 0 nothing, 1 a door opened, 2 a fish, 3 her supper.
What is laid on the bench is shown there as the thing it is, and is never taken. `kelda-fallen` counts what was not fish,
`kelda-door` the times the cooper's door has been opened for her. They are scores and not flags for the reason `devices.py`
gives: her steps may be done in any order beside the day's and the night's, and each flag more is an order to search."""
import stagecraft as sc
from acts import *
from catscene import scene as breakfast
from catscene.lines import t
from catscene.coat import TEXTURE
from catscene.scene import SKIES
from dsl import *
from guest import only

LINES = [t("Prrrrrr…", "呼噜噜……"),
         t("Don't. The cat is having a nap.", "别吵。猫在睡午觉。"),
         t("Prrrrrr. (One eye opens a crack, to see if you have gone.)", "呼噜噜。（一只眼睁开条缝，看你走了没有。）"),
         t("There are cows over there. Bother a cow. Cows can't talk. It is the best thing about them.", "那边有牛。去烦牛。牛不会说话，牛多好。"),
         t("…Still here.", "……还在。"),
         t("(She turns round and sits with her back to you. Her tail hits the ground, once.)", "（转过身，拿背对着你坐。尾巴在地上拍了一下。）"),
         t("That's seven. Most people stop at two.", "第七回了。一般人两回就走。"),
         t("Have you nothing to do, or only nothing in your hands?", "你是没事干，还是手闲着？")]
NINTH = t("Kelda. That's the cat's name. Remember it or don't. That bedsheet is in the cat's sun. Take it down. Don't come back after.",
          "凯尔达。猫的名字，爱记不记。那条床单挡着猫的太阳，去收了。收完别回来。")
FISH = t("(There is a fish painted in the bottom of an empty dish. She looks at the fish, and then at you.)", "（一只空碟子，碟底画着条鱼。她看看鱼，又看看你。）")
FELL = breakfast.lines.FELL
WAITS = t("Never mind. The cat will wait.", "算了。猫等着。")
DOOR = t("(She looks at the door, and then at you.)", "（她看看门，又看看你。）")
LOOKING = t("The cat was only looking.", "猫就看看。")
FOLDED = t("(A red blanket, folded. She looks at it, and then at you.)", "（一条红毯子，叠得好好的。她看看毯子，又看看你。）")
HUNGRY = t("Hungry.", "饿了。")
NOT_THAT = t("Not that. The cat is waiting for the main course.", "不是这个。猫等主菜。")
NOBODY = t("So you know. The cat helps nobody.", "先说好，猫谁也不帮。")
HAIR = t("Cat Hair", "猫毛")
AWAY = t("Walk away", "走开")
SHEET = [t("A bedsheet, drying.", "晾着一条床单。"), t("An empty line.", "晾衣绳空了。")]
BENCH = t("A bench.", "一条长凳。")
BLANKET = [t("A red blanket, folded.", "一条叠好的红毯子。"), t("It is quite flat.", "铺平了。")]

BY_DAY = dict(forbids=["feast-begun"])  # her line starts by day or not at all
PERSONA = ("a large grey cat", "a warm place and no conversation", "short, in the third person")
SPOT = at("cat-spot")
OPENING, FISHING, SUPPER = 1, 2, 3
# beside the door, never in front of it: a hand that reaches for the door would find her instead
BY_THE_DOOR, HER_STONE, HER_PLACE = at("cat-door", 1, 0, 1), at("cat-slab"), at("fire-quay", 1, 0, 2)
PUSH, LANDS = 26, 41  # ticks after a thing is laid on the bench


def hidden(type, id, where, needs=(), forbids=(), **own):
    return task(type, id, where, look={"announcement": "hidden"} if type == "when" else HIDDEN, needs=needs, forbids=forbids, **own)


def she(id, where, scenes, name="Kelda", later=True):
    p = person(id, name, where, PERSONA, scenes, entity="minecraft:cat", later=later)
    p["npc"].update(name_plate="hidden", variant={"variant": "minecraft:british_shorthair"})
    return p


def her(id="kelda"):
    return {"npc": "npc/" + id}


# string's looks on an item that no recipe wants, so no recipe pops up over her line
A_HAIR = {"type": "give-item", "item": "minecraft:phantom_membrane", "name": HAIR, "components": {"minecraft:item_model": "minecraft:string"}}


def pose(what, id="kelda"):
    return {"type": "pose", "audience": her(id), "pose": what}


def face(to, id="kelda"):
    return {"type": "face", "audience": her(id), "to": spot(*to) if isinstance(to, tuple) else to}


def turn(by, id="kelda"):
    return {"type": "turn", "audience": her(id), "by": by}


def walks(id, to, *arrives, speed=0.13):
    return {"type": "move-npc", "npc": "npc/" + id, "to": to if isinstance(to, dict) else {"anchor": to}, "speed": speed, "on_arrive": list(arrives)}


def voice(name, where, volume=0.7, pitch=0.8):
    return sound("entity.cat." + name, where, volume, pitch, "neutral")


def comes(id="kelda"):
    return [spawn(id), pose("sitting", id)]


def wants(n):
    return run("day/kelda/wants_%d" % n)


def score(name, v):
    """A clause of a condition, on a score of hers."""
    return "if score kelda-%s %s matches %s" % (name, sc.S, v)


def counts(id, *test, note="content/function/day/kelda/ keeps it."):
    return {"id": "condition/" + id, "subject": "party", "test": list(test), "note": note}


def party(effect):
    return dict(effect, audience="party")


def functions():
    given, S = "@e[type=minecraft:item_display,tag=ht_given,limit=1]", sc.S
    where, on = "positioned {{pos:anchor/cat-bench}}", lambda x, y, z: "~%g ~%g ~%g" % (x + 0.5, y, z + 0.5)
    flat = "transformation:{left_rotation:[0.7071f,0f,0f,0.7071f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.62f,0.62f,0.62f]}"
    count = lambda name, v, how="set": "scoreboard players %s kelda-%s %s %d" % (how, name, S, v)
    for n in range(4):
        sc.write("kelda/wants_%d" % n, ["scoreboard objectives add %s dummy" % S, count("wants", n), count("bench", 0)])
    sc.write("kelda/given", [
        "# What the player holds, laid on her bench: a picture of it. The thing itself never leaves the hand.", count("bench", 1),
        "kill @e[type=minecraft:item_display,tag=ht_given]",
        "execute %s run summon minecraft:item_display ~ ~ ~ {Tags:[\"ht_given\"],teleport_duration:3,brightness:{sky:15,block:8},%s}" % (where, flat),
        "execute %s run tp %s %s" % (where, given, on(0, 0.56, 0)),
        "item replace entity %s contents with minecraft:bowl" % given,
        "execute if items entity @s weapon.mainhand * run item replace entity %s contents from entity @s weapon.mainhand" % given])
    push = sc.Timeline("kelda/push", LANDS + 24)
    for k, z in ((PUSH - 9, 0.16), (PUSH, 0.34), (PUSH + 6, 0.58)):  # two taps, and the third one is the one
        push.on(k, "execute %s run tp %s %s" % (where, given, on(0, 0.56, z)), "execute %s run playsound minecraft:block.wood.place neutral @a ~ ~ ~ 0.5 1.9" % where)
    push.on(PUSH + 10, "execute %s run tp %s %s" % (where, given, on(0, 0.04, 0.72)))
    push.on(LANDS, "execute %s run playsound minecraft:entity.item.pickup neutral @a ~ ~ ~ 0.4 0.5" % where, "kill @e[type=minecraft:item_display,tag=ht_given]")
    push.on(LANDS + 24, "execute %s run %s" % (score("wants", FISHING), count("fallen", 1, "add")),
            "execute %s run %s" % (score("wants", SUPPER), count("refused", 1)), count("bench", 0))
    push.save()
    sc.write("kelda/door", [count("door", 1, "add")])
    cloth = [sc.placed("setblock ~%d ~ ~%d minecraft:red_carpet keep" % (x, z), "cat-blanket") for x in (-1, 0, 1) for z in (-1, 0, 1) if x or z]
    sc.write("kelda/spread", ["# Two blocks and a half each way, and not a crease in it."] + cloth)


def bench():
    """One bench, and whatever she is after: a fish by day or by night, and later her supper."""
    return {"id": "trigger/the-bench", "at": "anchor/cat-bench", "on": {"on": "use"}, "once": False, "audience": "presser",
            "prop": prop("spruce_slab[type=bottom,waterlogged=false]"), "answers": {"not_yet": BENCH}, "requires_conditions": ["condition/bench-is-free"],
            "effects": [run("day/kelda/given"), run("day/kelda/push"), face(("cat-bench",)), steps(
                (LANDS + 2, [only(party(say(FELL, "actionbar")), "she-wants-a-fish"), only(party(say(NOT_THAT, "actionbar")), "she-wants-supper"), face("watch")]))]}


def door():
    shut = 'if block {{pos:anchor/cat-door}} minecraft:oak_door[open=%s]'
    wanted = score("wants", OPENING)
    return ([{"id": "condition/door-opened-for-her", "subject": "party", "test": [wanted, shut % "true"]},
             {"id": "condition/door-shut-on-her", "subject": "party", "test": [wanted, shut % "false", score("door", "1..")]},
             {"id": "condition/door-three-times", "subject": "party", "test": [score("door", "3..")],
              "note": "content/function/day/kelda/door counts it, each time the door opens."}],
            [{"id": "trigger/door-opened-for-her", "on": {"on": "when", "condition": "condition/door-opened-for-her"}, "once": False,
              "effects": [run("day/kelda/door"), face(("cat-door", 0, 0, -3)), steps((26, [face("watch")]))]},
             {"id": "trigger/door-shut-on-her", "on": {"on": "when", "condition": "condition/door-shut-on-her"}, "once": False,
              "effects": [face(("cat-door",)), steps((14, [voice("stray_ambient", "cat-door")]))]}],
            {"id": "play/the-door-three-times", "given": gate(["sheet-down"]),
             "steps": [{"do": "go", "to": "anchor/cat-door"}, *({"do": d, **w} for _ in range(5) for d, w in (
                 ("use-block", {"at": "anchor/cat-door"}), ("wait", {"ticks": 12})))],
             "then": {"condition": "condition/door-three-times"}, "within": 60, "note": "Open, shut, open, shut, open."})


def part():
    functions()
    n = len(LINES)
    # what she does once you have walked away
    ways = {1: [voice("purr", "cat-spot", 1.0, 0.9)], 3: [voice("purr", "cat-spot", 1.0, 0.9)], 6: [face(("cat-spot", 0, 0, -4), "cat"), sound("block.grass.hit", "cat-spot", 1.0, 0.7)],
            7: [face("watch", "cat")]}
    pond = [stands(SPOT, "by the ruined pond, hungry", "kelda-hungry")]
    lies = [{"at": HER_PLACE, "doing": "unchanged", "dialogue": "unchanged"}]  # she may still be at the pond: she answers as she did
    conditions, triggers, play = door()
    purrs = [stands(SPOT, "only a cat, once supper is served", [LINES[0]], ["feast-begun"])]
    nap = [hidden("talk-to", "purr-%d" % (i + 1), "pond", npc="npc/cat", **BY_DAY) for i in range(n)]
    return {
        "quests": [
            quest("the-cats-nap", 1, "Bother a sleeping cat until she wakes up properly.", nap, "ashore", optional=True,
                  after_each={"purr-%d" % i: [flag("cat-%d" % i), *ways.get(i, [])] for i in range(1, n)}, done=[leave("cat"), *comes()]),
            quest("the-cats-sun", 1, "Hear the cat's name, and take down the sheet in her sun before supper.", [
                hidden("talk-to", "kelda", "pond", npc="npc/kelda", **BY_DAY),
                hidden("interact", "take-the-sheet", "pond", anchor="anchor/cat-sheet", prop=prop("white_stained_glass_pane[east=false,north=true,south=true,waterlogged=false,west=false]"),
                       answers={"not_yet": SHEET[0], "done": SHEET[1]}, **BY_DAY)],
                "the-cats-nap", optional=True, done=[
                    flag("sheet-down"), clip("sheet", "bare"), {"type": "set-block", "anchor": "anchor/cat-sheet", "block": "minecraft:air"},
                    sound("block.wool.break", "cat-sheet", 1.2, 0.8), wants(FISHING), face(("cat-sheet",)), steps((40, [voice("purr", "cat-spot", 0.8, 0.9), face("watch")]))]),
            # by day or by night, in the same places
            quest("the-cats-fish", 1, "Three things that are not fish.", [hidden("when", "three-not-fish", "pond", condition="condition/three-not-fish")],
                  "the-cats-sun", optional=True, done=[
                      party(say(WAITS, "actionbar")), wants(0), pose("standing"),
                      steps((50, [walks("kelda", BY_THE_DOOR, wants(OPENING), face(("cat-door",)), pose("sitting"), voice("stray_ambient", "cat-door"))]))]),
            quest("the-cats-door", 1, "A door, three times.", [hidden("when", "three-times", "cooper", condition="condition/door-three-times")],
                  "the-cats-fish", optional=True, done=[
                      wants(0), steps((30, [say(LOOKING, "actionbar")]), (70, [pose("standing")]),
                                                              (76, [walks("kelda", at("cat-door", 5, 0, -4), leave("kelda"), *comes("kelda-yard"))]))]),
            quest("the-cats-blanket", 2, "The red blanket, spread in the castle's highest yard.", [
                hidden("interact", "spread-the-blanket", "castle", ["the-town-is-a-ruin"], anchor="anchor/cat-blanket", prop=prop("red_carpet"),
                       answers={"not_yet": BLANKET[0], "done": BLANKET[1]})],
                "the-cats-door", ["the-cats-door", "the-turn"], optional=True, done=[
                    run("day/kelda/spread"), sound("block.wool.place", "cat-blanket", 1.4, 0.7), face(("cat-blanket",), "kelda-yard"),
                    steps((30, [face("watch", "kelda-yard"), voice("purr", "cat-slab", 1.0, 0.9)]),
                          (500, [pose("standing", "kelda-yard"), walks("kelda-yard", at("cat-slab", 4, 0, 5), leave("kelda-yard"), *comes("kelda-hungry"))]))]),
            quest("the-cats-supper", 2, "A dish that is not it.", [
                hidden("talk-to", "hungry", "pond", ["the-town-is-a-ruin"], npc="npc/kelda-hungry"),
                hidden("when", "bring-a-dish", "pond", ["the-town-is-a-ruin"], condition="condition/not-the-main-course", after=["obj/hungry"])],
                "the-cats-blanket", optional=True, after_each={"hungry": [wants(SUPPER)]}, done=[wants(0)]),
            quest("the-cats-walk", 2, "She is at the last fire before the party is.", [hidden("when", "the-last-fire-is-lit", "quay", condition="condition/quay-is-lit")],
                  "the-cats-supper", ["the-cats-supper", "the-rush"], optional=True, done=[
                      pose("standing", "kelda-hungry"), walks("kelda-hungry", HER_PLACE, pose("sitting", "kelda-hungry"), flag("by-the-last-fire"), speed=0.3)]),
            quest("the-cats-place", 2, "Her place at the last fire.", [
                hidden("reach-anchor", "her-place", "quay", ["quay-fire-lit", "by-the-last-fire"], anchor="anchor/fire-quay", radius=4)],
                "the-cats-walk", optional=True, done=[
                    pose("standing", "kelda-hungry"), face("watch", "kelda-hungry"), voice("purreow", "fire-quay", 1.0, 0.8), steps(
                        (16, [turn(50, "kelda-hungry"), voice("purr", "fire-quay", 1.0, 0.9)]), (22, [turn(-70, "kelda-hungry")]), (28, [face("watch", "kelda-hungry")]),
                        (34, [A_HAIR, sound("block.wool.hit", "fire-quay", 0.8, 1.2)]),
                        (60, [say(NOBODY, "actionbar"), face(("fire-quay",), "kelda-hungry"), pose("sitting", "kelda-hungry")])), flag("cat-hair")])],
        "people": [
            she("cat", SPOT, {
                "ashore": [stands(SPOT, "asleep in the sun", [LINES[0]])],
                "the-cats-nap": [stands(SPOT, "asleep in the sun", "cat-%d" % (i + 1), ["cat-%d" % i] if i else [], [*(["cat-%d" % (i + 1)] if i < n - 1 else []), "feast-begun"])
                                 for i in range(n)] + purrs,
                "the-cats-sun": GONE}, "Cat", later=False),
            she("kelda", SPOT, {
                "the-cats-sun": [stands(SPOT, "awake, and put out about a bedsheet", "kelda-name", forbids=["feast-begun"]), *purrs],
                "the-cats-fish": [stands(SPOT, "beside an empty bench", "kelda-fish")],
                "the-cats-door": [stands(BY_THE_DOOR, "beside a shut door", "kelda-door")],
                "the-cats-blanket": GONE}),
            she("kelda-yard", HER_STONE, {"the-cats-blanket": [stands(HER_STONE, "beside a folded blanket", "kelda-yard")], "the-cats-supper": GONE}),
            she("kelda-hungry", SPOT, {"the-cats-supper": pond, "the-cats-place": [stands(HER_PLACE, "in the party's place by the fire", "kelda-fire")],
                                       "the-street": pond, "the-guest": lies, "the-evening": lies,
                                       **{q: [stands(HER_PLACE, "in the party's place by the fire", "kelda-fire")] for q in ("the-cats-breakfast", "the-cats-word")}})],
        "dialogues": [
            talk("cat", *(node("cat-%d" % (i + 1), line, option(AWAY, "purr-%d" % (i + 1))) for i, line in enumerate(LINES))),
            talk("kelda", node("kelda-name", NINTH, option(AWAY, "kelda")), node("kelda-fish", FISH, option(AWAY)), node("kelda-door", DOOR, option(AWAY))),
            talk("kelda-yard", node("kelda-yard", FOLDED, option(AWAY))),
            talk("kelda-hungry", node("kelda-hungry", HUNGRY, option(AWAY, "hungry")), node("kelda-fire", LINES[0], option(AWAY)))],
        "conditions": [counts("three-not-fish", score("fallen", "3..")), counts("not-the-main-course", score("refused", "1")),
                       counts("bench-is-free", score("wants", "2.."), score("bench", 0)), counts("she-wants-a-fish", score("wants", FISHING)),
                       counts("she-wants-supper", score("wants", SUPPER)),
                       {"id": "condition/quay-is-lit", "subject": "party", "test": [flag_set("quay-fire-lit")]},
                       {"id": "condition/the-cat-is-there", "subject": "party", "test": ["if entity {{body:npc/cat}}"]}, *conditions],
        "triggers": [bench(), *triggers,
                     {"id": "trigger/the-cat-is-there", "on": {"on": "when", "condition": "condition/the-cat-is-there"}, "once": True, "effects": [pose("sitting", "cat"), built("sheet")]}],
        "plays": [play, *({"id": "play/" + id, "given": gate(needs), "steps": [{"do": "go", "to": "anchor/cat-bench"}, *({"do": d, **w} for _ in range(times) for d, w in (
            ("use-block", {"at": "anchor/cat-bench"}), ("wait", {"ticks": LANDS + 34})))], "then": {"condition": "condition/" + id}, "within": 40, "note": note}
            for id, needs, times, note in (("three-not-fish", ["sheet-down"], 3, "Whatever is in the hand, three times."),
                                           ("not-the-main-course", ["the-town-is-a-ruin"], 1, "Whatever is in the hand, once.")))],
        "assemblies": [{"id": "assembly/sheet", "rig": "rig/%s-cat-sheet" % NAME, "at": {"anchor": "anchor/cat-sheet"}, "facing": "south", "initial": "hang",
                        "seen_from": 64}]}
