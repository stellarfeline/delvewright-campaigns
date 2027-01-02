"""The cat. Nothing announces her line, points at it, or remarks on its absence: every objective here is hidden, has no title
and leaves only flags, and no name floats over her. She is a cat: she sits where she likes, walks off when she has had enough
and is somewhere else when you turn round. She is never gone before anybody's eyes: where she goes next she runs, all the way, and
faster than they do. What finishes her line is `cat-hair`; `catscene/` is what comes of it.

What she is after is `kelda-wants`, a score of `content/function/day/kelda/`: 0 nothing, 1 a door opened, 2 a fish, 3 her supper,
4 a blanket spread. While she is after a thing she goes to it every few seconds, and looks round (`asking`).
What is laid on the bench is shown there as the thing it is, and is never taken. `kelda-fallen` counts what was not fish,
`kelda-door` the times the cooper's door has been opened for her. They are scores and not flags for the reason `devices.py`
gives: her steps may be done in any order beside the day's and the night's, and each flag more is an order to search. The few flags
there are say how far she has got, for what she says to who asks her again."""
import bisect, json, math, os
import stagecraft as sc
import tells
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
PUT = t("(She sits down by the empty bench, and looks at it, and then at your hands.) Put it there.", "（她蹲在空凳子旁边，看看凳子，又看看你手里。）放这儿。")
FELL = breakfast.lines.FELL
WAITS = t("Never mind. The cat will wait.", "算了。猫等着。")
DOOR = t("(She looks at the door, and then at you.)", "（她看看门，又看看你。）")
LOOKING = t("The cat was only looking.", "猫就看看。")
FOLDED = t("(A red blanket, folded. She looks at it, and then at you.)", "（一条红毯子，叠得好好的。她看看毯子，又看看你。）")
HUNGRY = t("Hungry.", "饿了。")
GOES = t("The cat gets up and goes, back to where she slept in the sun.", "猫起身走了，回她白天晒太阳睡觉的地方去。")
# What she says to who asks again. She has no quest and gives no orders; but whoever listens knows what to do.
EMPTY = t("(She pats the empty bench with one paw, and looks at your hands.) There is nothing on this. The cat does not like it empty.",
          "（她伸爪拍拍空凳子，又看看你的手。）空的。猫不爱看它空着。")
ANOTHER = t("(She looks over the edge at what fell, and pats the bench again.) Not that. What else have you got?",
            "（她探头看看掉下去的那个，又拍拍凳子。）不是这个。还有别的没有？")
ONE_MORE = t("(Two things on the ground. She is looking at the bench, not at them.) One more, then. The cat has time.",
             "（地上两样了，她一眼也不看，只看凳子。）那就再来一样。猫有的是工夫。")
YOU_DO_IT = t("(She scratches at the door, and looks round.) This door won't mind the cat. You do it.", "（她挠了两下门，回头看你。）这门不听猫的。你来。")
TOO_SOON = t("The cat isn't here yet. Wait for her, then open it.", "猫还没到呢。等她来了再开。")
DRAUGHT = t("(She considers the door.) Open, there is a draught. Shut, it is stuffy.", "（她琢磨着那扇门。）开着有风。关上又闷。")
AGAIN = t("(She looks through the door, and past it.) Shut it and open it again. It may be better in there.", "（她朝门里看看，又看看别处。）关上，再开一回。兴许里头就不一样了。")
NOT_YET = t("(The stone is warm. She has shut her eyes.) Not now. When it gets dark, and cold.", "（石头晒得正暖，她眯着眼。）这会儿不用。等天黑了，凉了再说。")
HARD = t("(She treads on the folded blanket, all four feet.) Hard. It is always hard when it is folded.", "（她四只脚在叠好的毯子上踩了一圈。）硌得慌。叠着就是硌。")
STARES = t("(She sits down in front of the empty bench and stares at it.) Still hungry. Still empty.", "（她蹲到空凳子跟前，直盯着。）还饿着。还空着。")
LATER = t("(She has tucked her feet in.) The cat will have the main course. Go and see to your boat.", "（她把脚揣好了。）猫等主菜。忙你的船去。")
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
RUNS = 0.45  # blocks a tick: a player at a run does 0.28
OPENING, FISHING, SUPPER, SPREADING = 1, 2, 3, 4
# By night she walks home, from the castle to the pond by the road, the square and the street, and waits for nobody.
LEADS = 0.27  # blocks a tick, as fast as a player at a run
# Somebody this near the pond would be there before her, unless they are this near her, and so come with her: then she runs, so many times as fast.
AHEAD, WITH_HER, HASTE = 64, 24, 3
SEEN = 48  # nobody farther off than this sees a cat: a client draws one up to 41 blocks away
WAY = [("stop-courtyard", (215, 164, 103)), ("castle-gate", (246, 164, 80)), ("bridge", (246, 164, 52)), ("node-road-top", (184, 164, 29)),
       ("node-road-45", (123, 164, 38)), ("node-road-42", (108, 156, 59)), ("node-road-36", (54, 148, 62)), ("node-road-33", (54, 140, 102)),
       ("node-road-28", (95, 132, 107)), ("node-road-24", (123, 124, 126)), ("node-road-20", (108, 116, 155)), ("node-road-15", (61, 108, 155)),
       ("node-road-11", (54, 100, 198)), ("node-road-6", (95, 92, 203)), ("node-road-2", (123, 84, 222)), ("walk-1", (122, 82, 266)),
       ("node-street-3", (122, 78, 312)), ("node-flight-5", (122, 74, 346)), ("node-lane-5", (147, 74, 357)), ("cat-spot", (183, 74, 374))]
# beside the door, never in front of it: a hand that reaches for the door would find her instead
BY_THE_DOOR, HER_STONE, HER_PLACE = at("cat-door", 1, 0, 1), at("cat-slab"), at("fire-quay", 1, 0, 2)
EVERY = 11  # half seconds from one asking to the next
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
    for n in range(5):
        sc.write("kelda/wants_%d" % n, ["scoreboard objectives add %s dummy" % S, count("wants", n), count("bench", 0), count("clock", 5), "function " + sc.own("kelda/asks")])
    sc.write("kelda/asks", ["# Every so many half seconds while she is after something: 0, and she asks for it.", count("clock", 1, "add"),
                            "execute %s run %s" % (score("clock", "%d.." % EVERY), count("clock", 0)),
                            "execute %s run schedule function %s 10t" % (score("wants", "1.."), sc.own("kelda/asks"))])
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
    sc.write("kelda/too_soon", [sc.placed(tells.cue("too-soon", TOO_SOON, sc.MARKS["cooper"]["cat-door"][0], 9), "cat-door")])
    cloth = [sc.placed("setblock ~%d ~ ~%d minecraft:red_carpet keep" % (x, z), "cat-blanket") for x in (-1, 0, 1) for z in (-1, 0, 1) if x or z]
    sc.write("kelda/spread", ["# Two blocks and a half each way, and not a crease in it."] + cloth)


def way_home():
    """She walks home: a body of the town's own from the blanket to the bench, all the way in one go, by functions.
    `kelda-road` is the tick of her walk she is at, and no state of the players stops it. Whoever makes for the pond without her
    finds her there: she runs the rest of the way before their eyes who see her, and as soon as nobody does, she is at home.
    What she leaves on the ground is a wet print every three blocks, which gleams and stays till she has had her supper.
    The story learns one thing of it, that she is there: a step of a quest at each bend is a choice the build has to search."""
    count = lambda name, v, how="set": "scoreboard players %s kelda-%s %s %d" % (how, name, sc.S, v)
    she = sc.one("leader", "cat")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "way_home.json")) as f:
        route = json.load(f)["route"]
    far = [0.0]
    for a, b in zip(route, route[1:]):
        far.append(far[-1] + math.dist(a, b))
    def spot_at(d):
        i = min(max(bisect.bisect_right(far, d) - 1, 0), len(route) - 2)
        u = min(max((d - far[i]) / ((far[i + 1] - far[i]) or 1), 0), 1)
        return [a + (b - a) * u for a, b in zip(route[i], route[i + 1])]
    def off(d, mark):  # a mark is the middle of its cell's floor
        return "~%.2f ~%.2f ~%.2f" % tuple(v - m - c for v, m, c in zip(spot_at(d), mark, (0.5, 0, 0.5)))
    def heading(d):
        (x0, _, z0), (x1, _, z1) = spot_at(d - 0.7), spot_at(d + 0.7)
        return math.degrees(math.atan2(-(x1 - x0), z1 - z0))
    ends = [0.0]
    for _, (x, y, z) in WAY:  # each bend is farther on than the last, though the road passes close by itself
        i = min((i for i in range(len(route)) if far[i] > ends[-1]), key=lambda i: math.dist(route[i], (x + 0.5, y, z + 0.5)))
        assert math.dist(route[i], (x + 0.5, y, z + 0.5)) < 4, (x, y, z)
        ends.append(far[i])
    there = math.ceil(ends[-1] / LEADS)
    home = there + 26  # she has sat down as she of the bench will be made, and has done turning when that one takes her place
    until = [0] + [int(e / LEADS) for e in ends[1:-1]] + [home]  # the last tick of each part of the road
    rows, laid, printed = {}, [], 0
    def on(t, *lines):
        rows.setdefault(t, []).extend(lines)
    for k, (anchor, (ax, ay, az)) in enumerate(WAY):
        for t in range(until[k] + 1, min(until[k + 1], there) + 1):
            if t % 2 == 0 or t == there:
                d = min(t * LEADS, ends[-1])
                on(t, sc.placed("tp %s %s %.0f 0" % (she, off(d, (ax, ay, az)), heading(d)), anchor))
        four, lines = 0, []
        def lay():
            sc.write("kelda/prints_%d_%d" % (k, four), lines)
            t, call = min(there, int(printed * 3 / LEADS) + 4), "function " + sc.own("kelda/prints_%d_%d" % (k, four))
            on(t, call)
            laid.append("execute %s run %s" % (score("road", "..%d" % (t - 1)), call))
        while printed * 3 < ends[k + 1]:
            d = printed * 3 + 1.5
            (x, y, z), a = spot_at(d), math.radians(-heading(d) + 180) / 2
            printed += 1
            if len({round(spot_at(d + e)[1], 2) for e in (-1, 0, 1)}) > 1:
                continue  # a step: a print lies on even ground only
            cell = [math.floor(v) for v in (x, y, z)]
            half = [0.5 * (math.cos(2 * a) + math.sin(2 * a)), 0.5 * (math.cos(2 * a) - math.sin(2 * a))]
            lines.append(sc.placed(
                "summon minecraft:block_display ~%d ~%d ~%d {Tags:[\"ht_print\"],block_state:{Name:\"minecraft:lime_stained_glass\"},brightness:{block:11,sky:4},"
                "transformation:{translation:[%.3ff,%.3ff,%.3ff],left_rotation:[0f,%.4ff,0f,%.4ff],right_rotation:[0f,0f,0f,1f],scale:[1f,0.004f,1f]}}"
                % (cell[0] - ax, cell[1] - ay, cell[2] - az, x - cell[0] - 0.5 - half[0], y - cell[1] + 0.012, z - cell[2] - 0.5 - half[1], math.sin(a), math.cos(a)), anchor))
            if len(lines) == 4:
                lay()
                four, lines = four + 1, []
        if lines:
            lay()
    on(there + 2, "data modify entity %s Sitting set value 1b" % she, "rotate %s 180 0" % she)
    for k in range(len(WAY)):
        sc.write("kelda/leads_%d" % k, ["# Her way home, part %d of %d: one tick of it." % (k + 1, len(WAY))] + [
            "execute %s run %s" % (score("road", str(t)), line) for t in sorted(rows) if until[k] < t <= until[k + 1] for line in rows[t]])
    sc.write("kelda/step", ["# One tick of her walk.", count("road", 1, "add")] + [
        "execute %s run return run function %s" % (score("road", "%d..%d" % (until[k] + 1, until[k + 1])), sc.own("kelda/leads_%d" % k)) for k in range(len(WAY))])
    step, ahead = "function " + sc.own("kelda/step"), score("ahead", "1")
    sc.write("kelda/road", ["# Every tick while she is on the road. Is anybody making for the pond without her?", count("ahead", 0),
                            "execute positioned {{pos:anchor/cat-spot}} as @a[gamemode=adventure,distance=..%d] at @s unless entity %s run %s"
                            % (AHEAD, she.replace("limit=1", "limit=1,distance=..%d" % WITH_HER), count("ahead", 1)),
                            "# Then she is there, as soon as nobody sees her go; until then she runs.",
                            "execute %s at %s unless entity @a[distance=..%d] run return run function %s" % (ahead, she, SEEN, sc.own("kelda/unseen")), step]
             + ["execute %s run %s" % (ahead, step)] * (HASTE - 1)
             + ["execute %s run schedule function %s 1t" % (score("road", "..%d" % (home - 1)), sc.own("kelda/road"))])
    sc.write("kelda/unseen", ["# She is at home, and her prints lie all the way.", count("road", 0, "add")] + laid + [count("road", home)])
    sc.write("kelda/goes_home", ["# In the place of her who sat by the blanket, in the same tick."] + [
        sc.placed("summon minecraft:cat ~ ~ ~ {variant:\"minecraft:british_shorthair\",NoAI:1b,Silent:1b,Invulnerable:1b,NoGravity:1b,PersistenceRequired:1b,Sitting:0b,Tags:[\"%s\",\"%s_leader\"]}" % (sc.BODY, sc.S), WAY[0][0]),
        sc.placed("tp %s %s %.0f 0" % (she, off(0, WAY[0][1]), heading(0)), WAY[0][0]),
        "scoreboard objectives add %s dummy" % sc.S, count("road", 0), "function " + sc.own("kelda/road")])
    sc.write("kelda/is_home", ["# She of the bench takes the place of her who walked, in the same tick."] + sc.away(she)
             + ["# If the server stopped at this very moment, her who walked is not back yet: once more, then.", "schedule function %s 200t" % sc.own("kelda/is_gone")])
    sc.write("kelda/is_gone", sc.away(she))
    return home


def asks(id, *test):
    return counts(id, score("clock", 0), *test)


def paws(id, at_, noise, *cry, sit=True):
    """She gets up, goes at the thing with a paw, says so, and looks round at whoever is there."""
    scratch = [(k, [sound(noise, at_[0], 0.9, 1.5 + 0.05 * k % 0.2, "neutral"), turn(by, id)]) for k, by in ((6, 14), (10, -24), (14, 22), (18, -12))]
    return [pose("standing", id), face(at_, id), steps(*scratch, (8, [{"type": "hop", "height": 0.25, "audience": her(id)}]), (28, [face("watch", id), *cry]),
                                                       (44, [pose("sitting", id)] if sit else []))]


def asking():
    """What she is after, acted: again and again, until it is done."""
    shut = 'if block {{pos:anchor/cat-door}} minecraft:oak_door[open=%s]'
    cry = lambda name, where, pitch=0.8: voice(name, where, 0.9, pitch)
    beg = [cry("beg_for_food", "cat-bench", 0.9)]
    return ([asks("she-asks-at-the-door", score("wants", OPENING), shut % "false"), asks("she-minds-the-draught", score("wants", OPENING), shut % "true"),
             asks("she-asks-for-a-fish", score("wants", FISHING), score("bench", 0)), asks("she-asks-for-supper", score("wants", SUPPER), score("bench", 0)),
             asks("she-asks-for-the-blanket", score("wants", SPREADING), flag_set("the-town-is-a-ruin"))],
            [{"id": "trigger/" + id, "on": {"on": "when", "condition": "condition/" + id}, "once": False, "effects": e} for id, e in (
                ("she-asks-at-the-door", paws("kelda", ("cat-door",), "item.brush.brushing.generic", cry("stray_ambient", "cat-door"))),
                # it is open, and she has not gone in: she sits with her back to it, and looks round at it now and then
                ("she-minds-the-draught", [face(("cat-door",)), steps((12, [cry("hiss", "cat-door", 1.3)]), (24, [face("watch")]), (44, [face(("cat-door", 5, 0, 5))]))]),
                ("she-asks-for-a-fish", paws("kelda", ("cat-bench",), "block.wood.hit", cry("stray_ambient", "cat-bench"))),
                ("she-asks-for-supper", paws("kelda-hungry", ("cat-bench",), "block.wood.hit", *beg)),
                ("she-asks-for-the-blanket", paws("kelda-yard", ("cat-blanket",), "block.wool.step", cry("purreow", "cat-slab"))))])


def bench():
    """One bench, and whatever she is after: a fish by day or by night, and later her supper."""
    return {"id": "trigger/the-bench", "at": "anchor/cat-bench", "on": {"on": "use"}, "once": False, "audience": "presser",
            "prop": prop("spruce_slab[type=bottom,waterlogged=false]"), "answers": {"not_yet": BENCH}, "requires_conditions": ["condition/bench-is-free"],
            "effects": [run("day/kelda/given"), run("day/kelda/push"), face(("cat-bench",)), steps(
                (LANDS + 2, [only(party(say(FELL, "actionbar")), "she-wants-a-fish"), only(party(say(NOT_THAT, "actionbar")), "she-wants-supper"), face("watch")]))]}


# how far she has got, for what she says when she is asked again
SO_FAR = {"one-fell": ("fallen", "1.."), "two-fell": ("fallen", "2.."), "opened-once": ("door", "1.."), "opened-twice": ("door", "2..")}


def hints(where, doing, *said):
    """`(node, the flag from which on she says it)`, the plainest last."""
    return [stands(where, doing, n, [f] if f else [], [g for _, g in said[k + 1:]]) for k, (n, f) in enumerate(said)]


def asked(what):
    o = option(AWAY)
    return dict(o, effects=[flag("asked-at-the-" + what)], happening=beat("learns", "She has been asked what she is after."))


def door():
    shut = 'if block {{pos:anchor/cat-door}} minecraft:oak_door[open=%s]'
    wanted = score("wants", OPENING)
    return ([{"id": "condition/door-opened-for-her", "subject": "party", "test": [wanted, shut % "true"]},
             {"id": "condition/door-opened-too-soon", "subject": "party", "test": [flag_set("sheet-down"), score("wants", OPENING).replace("if ", "unless ", 1), score("door", "3..").replace("if ", "unless ", 1), shut % "true"],
              "note": "Whoever ran ahead of her: it does not count before she is there, and they are told so."},
             {"id": "condition/door-shut-on-her", "subject": "party", "test": [wanted, shut % "false", score("door", "1..")]},
             {"id": "condition/door-three-times", "subject": "party", "test": [score("door", "3..")],
              "note": "content/function/day/kelda/door counts it, each time the door opens."}],
            [{"id": "trigger/door-opened-for-her", "on": {"on": "when", "condition": "condition/door-opened-for-her"}, "once": False,
              "effects": [run("day/kelda/door"), face(("cat-door", 0, 0, -3)), steps((26, [face("watch")]), (50, [face(("cat-door", 5, 0, 5))]))]},
             {"id": "trigger/door-opened-too-soon", "on": {"on": "when", "condition": "condition/door-opened-too-soon"}, "once": False,
              "effects": [run("day/kelda/too_soon")]},
             {"id": "trigger/door-shut-on-her", "on": {"on": "when", "condition": "condition/door-shut-on-her"}, "once": False,
              "effects": [face(("cat-door",)), steps((14, [voice("stray_ambient", "cat-door")]))]}],
            {"id": "play/the-door-three-times", "given": gate(["sheet-down"]),
             "steps": [{"do": "go", "to": "anchor/cat-door"}, *({"do": d, **w} for _ in range(5) for d, w in (
                 ("use-block", {"at": "anchor/cat-door"}), ("wait", {"ticks": 12})))],
             "then": {"condition": "condition/door-three-times"}, "within": 60, "note": "Open, shut, open, shut, open."})


def part():
    functions()
    home = way_home()
    sc.write("kelda/dries", ["kill @e[type=minecraft:block_display,tag=ht_print]"])
    n = len(LINES)
    # what she does once you have walked away
    ways = {1: [voice("purr", "cat-spot", 1.0, 0.9)], 3: [voice("purr", "cat-spot", 1.0, 0.9)], 6: [face(("cat-spot", 0, 0, -4), "cat"), sound("block.grass.hit", "cat-spot", 1.0, 0.7)],
            7: [face("watch", "cat")]}
    pond = [stands(SPOT, "by the ruined pond, hungry", "kelda-hungry")]
    lies = [{"at": HER_PLACE, "doing": "unchanged", "dialogue": "unchanged"}]  # she may still be at the pond: she answers as she did
    conditions, triggers, play = door()
    she_asks, acts = asking()
    followed = [counts("she-is-home", score("road", "%d.." % home)), {"id": "condition/she-goes-home", "subject": "party", "test": [flag_set("she-goes-home")]},
                {"id": "condition/she-is-on-the-road", "subject": "party", "test": [flag_set("she-is-on-the-road")]}]
    so_far = [counts(f, score(*test)) for f, test in SO_FAR.items()]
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
            quest("the-cats-fish", 1, "Three things laid on a bench.", [hidden("when", "three-not-fish", "pond", condition="condition/three-not-fish")],
                  "the-cats-sun", optional=True, done=[
                      party(say(WAITS, "actionbar")), wants(0), pose("standing"),
                      steps((50, [walks("kelda", BY_THE_DOOR, wants(OPENING), face(("cat-door",)), pose("sitting"), voice("stray_ambient", "cat-door"))]))]),
            quest("the-cats-door", 1, "A door, three times.", [hidden("when", "three-times", "cooper", condition="condition/door-three-times")],
                  "the-cats-fish", optional=True, done=[
                      wants(0), steps((30, [say(LOOKING, "actionbar")]), (70, [pose("standing"), face(("cat-door", 0, 0, 5))]), (90, [voice("purreow", "cat-door", 1.0)]),
                                      # up the street, across the square and up the road to the castle: a cat runs faster than anybody can follow.
                                      # The rest of the road is the next quest's: a step whose own run lasts two minutes is waited for by every play behind it
                                      (96, [walks("kelda", at("node-road-6"), flag("she-is-on-the-road"), speed=RUNS)]))]),
            quest("the-cats-road", 1, "She runs on, up to the castle.", [hidden("when", "on-the-road", "square", condition="condition/she-is-on-the-road")],
                  "the-cats-door", optional=True, done=[walks("kelda", HER_STONE, leave("kelda"), *comes("kelda-yard"), wants(SPREADING), speed=RUNS)]),
            quest("the-cats-blanket", 2, "The red blanket, spread in the castle's highest yard.", [
                hidden("interact", "spread-the-blanket", "castle", ["the-town-is-a-ruin"], anchor="anchor/cat-blanket", prop=prop("red_carpet"),
                       answers={"not_yet": BLANKET[0], "done": BLANKET[1]})],
                "the-cats-road", ["the-cats-road", "the-turn"], optional=True, done=[
                    wants(0), run("day/kelda/spread"), sound("block.wool.place", "cat-blanket", 1.4, 0.7), face(("cat-blanket",), "kelda-yard"),
                    steps((30, [face("watch", "kelda-yard"), voice("purr", "cat-slab", 1.0, 0.9)]),
                          (500, [party(say(GOES)), leave("kelda-yard"), flag("she-goes-home")]))]),
            quest("the-cats-way", 2, "She goes back to the pond, all the way in one go.", [
                hidden("when", "she-is-home", "pond", ["the-town-is-a-ruin"], condition="condition/she-is-home")],
                "the-cats-blanket", optional=True, done=[run("day/kelda/is_home"), *comes("kelda-hungry")]),
            quest("the-cats-supper", 2, "A dish that is not it.", [
                hidden("talk-to", "hungry", "pond", ["the-town-is-a-ruin"], npc="npc/kelda-hungry"),
                hidden("when", "bring-a-dish", "pond", ["the-town-is-a-ruin"], condition="condition/not-the-main-course", after=["obj/hungry"])],
                "the-cats-way", optional=True, after_each={"hungry": [flag("cat-hungry"), wants(SUPPER)]}, done=[wants(0), run("day/kelda/dries")]),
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
                "the-cats-fish": hints(SPOT, "beside an empty bench", ("kelda-bench", None), ("kelda-empty", "asked-at-the-bench"), ("kelda-another", "one-fell"), ("kelda-one-more", "two-fell")),
                "the-cats-door": hints(BY_THE_DOOR, "beside a shut door", ("kelda-door", None), ("kelda-hands", "asked-at-the-door"), ("kelda-draught", "opened-once"), ("kelda-again", "opened-twice")),
                "the-cats-road": [stands(at("node-road-6"), "on the road to the castle, and gone the next moment", "kelda-again")],
                "the-cats-blanket": GONE}),
            she("kelda-yard", HER_STONE, {"the-cats-blanket": [stands(HER_STONE, "beside a folded blanket, in the sun", "kelda-warm", forbids=["the-town-is-a-ruin"]), *hints(HER_STONE, "beside a folded blanket", ("kelda-yard", "the-town-is-a-ruin"), ("kelda-hard", "asked-at-the-blanket"))], "the-cats-way": GONE}),
            she("kelda-hungry", SPOT, {"the-cats-supper": hints(SPOT, "by the ruined pond, hungry", ("kelda-hungry", None), ("kelda-stares", "cat-hungry")),
                                       "the-cats-walk": [stands(SPOT, "by the ruined pond, waiting", "kelda-later")], "the-cats-place": [stands(HER_PLACE, "in the party's place by the fire", "kelda-fire")],
                                       "the-street": pond, "the-guest": lies, "the-evening": lies,
                                       **{q: [stands(HER_PLACE, "in the party's place by the fire", "kelda-fire")] for q in ("the-cats-breakfast", "the-cats-word")}})],
        "dialogues": [
            talk("cat", *(node("cat-%d" % (i + 1), line, option(AWAY, "purr-%d" % (i + 1))) for i, line in enumerate(LINES))),
            talk("kelda", node("kelda-name", NINTH, option(AWAY, "kelda")), node("kelda-bench", PUT, asked("bench")), *(node(n, words, option(AWAY)) for n, words in (("kelda-empty", EMPTY), ("kelda-another", ANOTHER), ("kelda-one-more", ONE_MORE))),
                 node("kelda-door", DOOR, asked("door")), *(node(n, words, option(AWAY)) for n, words in (("kelda-hands", YOU_DO_IT), ("kelda-draught", DRAUGHT), ("kelda-again", AGAIN)))),
            talk("kelda-yard", node("kelda-yard", FOLDED, asked("blanket")), node("kelda-warm", NOT_YET, option(AWAY)), node("kelda-hard", HARD, option(AWAY))),
            talk("kelda-hungry", node("kelda-hungry", HUNGRY, option(AWAY, "hungry")), node("kelda-stares", STARES, option(AWAY)), node("kelda-later", LATER, option(AWAY)), node("kelda-fire", LINES[0], option(AWAY)))],
        "conditions": [counts("three-not-fish", score("fallen", "3..")), counts("not-the-main-course", score("refused", "1")),
                       counts("bench-is-free", score("wants", "2..3"), score("bench", 0)), counts("she-wants-a-fish", score("wants", FISHING)),
                       counts("she-wants-supper", score("wants", SUPPER)),
                       {"id": "condition/quay-is-lit", "subject": "party", "test": [flag_set("quay-fire-lit")]},
                       {"id": "condition/the-cat-is-there", "subject": "party", "test": ["if entity {{body:npc/cat}}"]}, *conditions, *she_asks, *so_far, *followed],
        "triggers": [bench(), *triggers, *acts, {"id": "trigger/she-goes-home", "on": {"on": "when", "condition": "condition/she-goes-home"}, "once": True, "effects": [run("day/kelda/goes_home")]},
                     *({"id": "trigger/" + f, "on": {"on": "when", "condition": "condition/" + f}, "once": True, "effects": [flag(f)]} for f in SO_FAR),
                     {"id": "trigger/the-cat-is-there", "on": {"on": "when", "condition": "condition/the-cat-is-there"}, "once": True, "effects": [pose("sitting", "cat"), built("sheet")]}],
        "plays": [play, {"id": "play/she-is-home", "given": gate(["she-goes-home", "the-town-is-a-ruin"]), "steps": [{"do": "go", "to": "anchor/cat-spot"}, {"do": "wait", "ticks": 200}],
                          "then": {"condition": "condition/she-is-home"}, "within": 60, "note": "Somebody stands at the pond already: they do not wait for her."}, *({"id": "play/" + id, "given": gate(needs), "steps": [{"do": "go", "to": "anchor/cat-bench"}, *({"do": d, **w} for _ in range(times) for d, w in (
            ("use-block", {"at": "anchor/cat-bench"}), ("wait", {"ticks": LANDS + 34})))], "then": {"condition": "condition/" + id}, "within": 40, "note": note}
            for id, needs, times, note in (("three-not-fish", ["sheet-down"], 3, "Whatever is in the hand, three times."),
                                           ("not-the-main-course", ["the-town-is-a-ruin"], 1, "Whatever is in the hand, once.")))],
        "assemblies": [{"id": "assembly/sheet", "rig": "rig/%s-cat-sheet" % NAME, "at": {"anchor": "anchor/cat-sheet"}, "facing": "south", "initial": "hang",
                        "seen_from": 64}]}
