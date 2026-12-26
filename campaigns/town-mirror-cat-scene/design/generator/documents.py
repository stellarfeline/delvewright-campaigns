"""The level's documents: the world, one class, one quest, and the scene, cut by
cut. What moves is in `stagecraft.py`, what is said in `lines.py`."""
import json, os
import lines, rigs
import stagecraft as sc
from lines import t
from place import *


def save(name, stage, content):
    with open(os.path.join(CAMPAIGN, name), "w") as f:
        json.dump({"campaign_id": NAME, "content": content, "dsl_version": DSL, "stage": stage}, f, indent=2,
                  sort_keys=True, ensure_ascii=False)
        f.write("\n")


def mark(x, y, z):
    return {"anchor": "anchor/base", "offset": [x - BASE[0], y - BASE[1], z - BASE[2]]}


def say(part, style="subtitle"):
    return {"type": "narrate", "style": style, "text": t(*part)}


def spoken(tick, line, each=30):
    """A line from `lines.py`, its subtitles one after another."""
    return [(tick + i * each, [say(part)]) for i, part in enumerate(line)]


def sound(name, x=None, y=None, z=None, volume=1.0, pitch=1.0, category="block"):
    e = {"type": "play-sound", "sound": "minecraft:" + name, "volume": volume, "pitch": pitch, "category": category}
    if x is not None:
        e["at"] = dict(mark(x, y, z), at="anchor")
    return e


def run(f):
    return {"type": "run", "function": "cat-scene/" + f}


def clip(what, name):
    return {"type": "play-clip", "assembly": "assembly/" + what, "clip": name}


def block(anchor, b):
    return {"type": "set-block", "anchor": "anchor/" + anchor, "block": "minecraft:" + b}


def put(state, v):
    return {"type": "set-state", "state": "state/" + state, "value": v}


def puff(name, x, y, z, count, spread, speed=0.0):
    return {"type": "particle", "particle": "minecraft:" + name, "count": count, "speed": speed, "spread": list(spread),
            "at": mark(x, y, z)}


def steps(*rows):
    at = {}
    for tick, effects in rows:
        at.setdefault(int(tick), []).extend(effects)
    return {"type": "sequence", "steps": [{"at_ticks": k, "effects": at[k]} for k in sorted(at)]}


def shot(seconds, path, look, subject="landscape"):
    return {"seconds": seconds, "path": [mark(*p) for p in path], "look_at": mark(*look), "subject": subject}


BLACK = shot(1, [(DARK[0] - 1, DARK[1], DARK[2])], (DARK[0] + 1, DARK[1], DARK[2]))


def black(seconds):
    return dict(BLACK, seconds=seconds)


def lamps(lit):
    b = "ochre_froglight[axis=y]" if lit else "yellow_terracotta"
    glow = f"light[level={15 if lit else 0},waterlogged=false]"
    return [block(f"lamp-{i + 1}", b) for i in range(len(LAMPS))] + [block(f"glow-{i + 1}", glow) for i in range(len(GLOW))]


def blind(seconds):
    """Over a join between two cuts, and gone before the next picture."""
    return {"type": "give-effect", "effect": "minecraft:blindness", "seconds": seconds, "hide_particles": True}


HUSH = {"type": "stop-sound"}
RIGS = {"guest": "wait", "paw": "high", "platter": "gone", "bones": "gone", "last-piece": "gone",
        "chicken": "rest", "turnips": "rest", "cakes": "rest"}


def scene_first():
    """The table again. Everybody expects the black screen."""
    a, end = sc.shots([1, 4, 3, 4, 2])
    cut = {"type": "cutscene", "shots": [
        black(1),
        shot(4, [(110, 88, 240), (114, 87, 240)], (134, 90, 240)),
        shot(3, [(121, 85, 240)], (119, 85, 239)),
        shot(4, [(122, 87, 240), (127, 88, 240), (131, 90, 240)], (140, 91, 240)),
        shot(2, [(131, 90, 240)], (140, 91, 240)),
    ], "then": [run("beside")]}
    hum = [(a[1] + 20 * k, [sound("block.fire.ambient", 120, 86, 240, 1.0, 0.9)]) for k in range(0, 9, 2)]
    beat = [(a[3] + k, [sound("entity.warden.heartbeat", 134, 90, 240, 2.0 + 0.02 * k, 0.7 + k / 160)])
            for k in (0, 18, 34, 48, 60, 70)]
    return [cut, steps(
        (0, [sound("ambient.underwater.enter", volume=1.0, pitch=0.6), sound("entity.generic.splash", volume=0.8, pitch=0.6)]),
        (14, [sound("block.chain.place", 122, 85, 240, 0.7, 1.8)]),
        (a[1] + 6, [sound("block.chain.hit", 126, 85, 239, 0.8, 1.9)]),
        (a[1] + 30, [sound("block.chain.place", 123, 85, 241, 0.8, 1.7)]),
        (a[1] + 52, [sound("block.chain.hit", 127, 85, 241, 0.8, 2.0)]),
        (a[1] + 40, [sound("entity.warden.ambient", 138, 90, 240, 2.0, 0.6)]),
        *hum, *beat,
        (a[3] - 6, [clip("guest", "open"), sound("entity.warden.nearby_closest", 134, 90, 240, 3.0, 0.5)]),
        (a[3] + 20, [sound("entity.ravager.roar", 134, 90, 240, 3.0, 0.5)]),
        # here comes the black screen; everything stops, and it does not come
        (a[4], [HUSH]),
    )]


def scene_second(lengths):
    A, X = sc.AT, DISHES
    S = sc.SECOND

    def dish_shot(n):
        """From where the dish will go: the dish, the cat behind it, and behind her those who are watching."""
        return shot(S[n], [(X[n] - 2, 86, 242)], (X[n], 85, 240), {"assembly": "assembly/" + n})

    cut = {"type": "cutscene", "shots": [
        dish_shot("chicken"),
        dish_shot("turnips"),
        dish_shot("cakes"),
        shot(S["rows"], [(133, 87, 240)], (122, 84, 240)),
        shot(S["head"], [(127, 85, 241)], (137, 90, 240)),
        shot(S["cat"], [(132, 85, 240)], (130, 85, 240)),
        shot(S["guest"], [(130, 90, 240), (131, 90, 240)], (139, 93, 240)),
        shot(S["again"], [(127, 85, 241)], (137, 90, 240)),
        shot(S["maren"], [(130, 86, 240)], (129, 85, 238)),
        shot(S["answer"], [(132, 85, 240)], (130, 85, 240)),
        shot(S["paw"], [(113, 97, 240)], (138, 92, 240)),
        black(S["dark"]),
    ], "then": [{"type": "teleport", "from": "party", "to": {"anchor": "anchor/beside"}}, block("held-1", "air"), block("held-2", "air"), block("held-3", "air"), block("held-4", "air"), put("phase", 5)]}
    rows = []
    for n, x in X.items():
        hit = sc.CRASH[n]
        rows += [(sc.PUSH[n] - 1, [clip(n, "push")]),
                 (hit, [sound("block.glass.break", x, 84, 242, 1.4, 0.9), sound("block.decorated_pot.shatter", x, 84, 242, 1.2, 1.1),
                        puff("poof", x, 84, 242, 6, (0.2, 0.05, 0.2), 0.02)]),
                 *spoken(hit + 12, lines.FELL)]
        taps = {"chicken": (0, 13, 26), "turnips": (0, 10), "cakes": (0,)}[n]
        rows += [(sc.PUSH[n] + k, [sound("block.stone.place", x, 85, 241, 0.7, 1.9)]) for k in taps]
    p, hit = A["paw"], A["paw"] + 50
    laid = [{"type": "spawn-assembly", "assembly": "assembly/" + n} for n in X]  # they stand already; the build asks to see it
    return laid + [cut, steps(
        *rows,
        (A["head"] + 8, [clip("guest", "stare")]),
        (A["head"] + 10, [sound("entity.warden.ambient", 137, 91, 240, 1.2, 1.4)]),
        *spoken(A["cat"] + 10, lines.SPEECH[0]),
        (A["guest"] + 2, [clip("guest", "shut")]),
        *spoken(A["guest"] + 14, lines.SPEECH[1]),
        (A["guest"] + 62, [clip("guest", "glance"), sound("entity.generic.eat", 137, 91, 240, 1.5, 0.5)]),
        *spoken(A["again"] + 8, lines.SPEECH[2]),
        *spoken(A["maren"] + 8, lines.MAREN),
        *spoken(A["answer"] + 14, lines.ANSWER[0]),
        *spoken(A["answer"] + 58, lines.ANSWER[1], 26),
        # the sky
        (p + 14, [clip("guest", "up")]),
        (p + 24, [sound("item.trident.riptide_3", 138, 100, 240, 3.0, 0.5)]),
        (hit - 28, [clip("paw", "fall")]),
        (hit - 1, [clip("guest", "flat")]),
        (hit, [HUSH, sound("entity.generic.explode", 138, 86, 240, 3.0, 0.5), sound("block.wool.fall", 138, 86, 240, 3.0, 0.5),
               puff("explosion", 138, 85, 240, 8, (5, 0.6, 5)), puff("campfire_cosy_smoke", 138, 85, 240, 60, (6, 0.4, 6), 0.05)]),
        (hit + 15, lamps(False) + [block("guest", "air"), sound("block.candle.extinguish", 120, 90, 240, 3.0, 0.7)]),
        # nothing; and then one sizzle
        (A["dark"], [HUSH, clip("paw", "gone"), clip("guest", "gone")]),
        (A["dark"] + 15, [blind(3)]),
        (A["dark"] + 22, [sound("block.lava.extinguish", volume=1.0, pitch=0.8), sound("block.fire.extinguish", volume=1.0, pitch=0.6)]),
        (A["dark"] + 24, [sound("block.lava.extinguish", volume=0.6, pitch=1.3)]),
        (A["dark"] + 45, [clip("platter", "served")] + [clip(n, "gone") for n in X]),
    )]


def scene_third():
    a, end = sc.shots([1, 5, 3, 2, 5, 4])
    steam = [(a[1] + k, [puff("campfire_cosy_smoke", 118, 89, 240, 3, (2.2, 0.4, 1.0), 0.01),
                         puff("cloud", 118, 88, 240, 4, (2.4, 0.4, 1.0), 0.01)]) for k in range(0, 160, 8)]
    cut = {"type": "cutscene", "shots": [
        black(1),
        shot(5, [(129, 88, 245), (128, 87, 245)], (119, 87, 240)),
        shot(3, [(128, 86, 243)], (121, 86, 240)),
        black(2),
        shot(5, [(116, 103, 229), (118, 102, 230)], (125, 84, 248)),
        shot(4, [(114, 86, 242)], (114, 85, 239)),
    ], "then": [run("last_click"), run("face_cat"), put("phase", 2)]}
    return [cut, run("third"), steps(
        (a[1], lamps(True) + [block("guest", "light[level=13,waterlogged=false]"),
                              sound("block.note_block.bell", 118, 88, 240, 2.0, 1.4),
                              sound("block.fire.extinguish", 118, 87, 240, 0.7, 1.2)]),
        *steam,
        *spoken(a[2] + 12, lines.SERVED),
        (a[3] + 2, [HUSH, clip("platter", "gone"), clip("bones", "lie"), clip("last-piece", "rest"), run("morning"),
                    {"type": "set-time", "time": "day"},
                    {"type": "set-atmosphere", "place": "area/square", "atmosphere": "atmosphere/morning"}]),
        (a[4] + 6, [sound("entity.parrot.ambient", 112, 92, 232, 1.0, 1.6, "neutral")]),
        (a[4] + 44, [sound("entity.parrot.ambient", 130, 92, 236, 1.0, 1.9, "neutral")]),
        (a[5] + 14, [clip("last-piece", "offer")]),
        *[(a[5] + 14 + k, [sound("block.stone.place", 114, 85, 240, 0.7, 1.9)]) for k in (0, 12, 24)],
    )]


def begin(lengths):
    return [put("phase", 1), run("setup"), blind(1),
            {"type": "set-time", "time": "midnight"},
            {"type": "set-atmosphere", "place": "area/square", "atmosphere": "atmosphere/night"},
            *lamps(True), block("guest", "light[level=13,waterlogged=false]"),
            *[{"type": "spawn-assembly", "assembly": "assembly/" + r} for r in RIGS],
            *[clip(r, c) for r, c in RIGS.items()],
            {"type": "teleport", "from": "party", "to": {"anchor": "anchor/trench"}},
            steps((3, [block(f"held-{i + 1}", "iron_trapdoor[facing=east,half=bottom,open=true,powered=false,waterlogged=false]")
                       for i in range(4)]), (6, [put("phase", 4)]))]


def write():
    lengths = rigs.write()
    sc.save(lengths)
    sc.write("face_cat", [sc.turn_party(114.5, WALK + 1.5, 238.4)])
    n = len(lines.CLICKS)
    conditions = [{"id": f"condition/click-{i + 1}", "subject": "party", "test": [f"if score clicks {sc.S} matches {i + 1}"],
                   "note": "Counted by content/function/clicked."} for i in range(n)]
    conditions += [{"id": "condition/last-click", "subject": "party", "test": [f"if score clicks {sc.S} matches 101"]},
                   {"id": "condition/watched", "subject": "party", "test": ["if score {{score:state/watched}} matches 1.."]}]
    triggers = [{"id": "trigger/bell", "at": "anchor/bell", "on": {"on": "use"}, "once": False,
                 "prop": {"block": "minecraft:bell[attachment=floor,facing=south,powered=false]"},
                 "requires_state": [{"op": "equals", "state": "state/phase", "value": 0}],
                 "answers": {"not_yet": t("It is playing.", "正在演。")},
                 "highlight": {"within": 12}, "effects": begin(lengths)}]
    for i, (line, sniffs) in enumerate(lines.CLICKS):
        last = i == n - 1
        out = []
        if sniffs or last:
            out.append(run("smell"))
        if sniffs:
            rows = spoken(6, lines.SNIFFS) + spoken(52, line)
        else:
            rows = spoken(0, line)
            if i:
                rows.append((0, [sound("entity.cat.stray_ambient", 119, 85, 241, 0.7, 0.8, "neutral")]))
        out.append(steps(*rows))
        if last:
            out.append(steps((92, [put("phase", 3)])))
        triggers.append({"id": f"trigger/click-{i + 1}", "on": {"on": "when", "condition": f"condition/click-{i + 1}"},
                         "once": False, "effects": out})
    conditions.append({"id": "condition/inspects", "subject": "party", "test": ["if score {{score:state/phase}} matches 3"]})
    triggers.append({"id": "trigger/inspects", "on": {"on": "when", "condition": "condition/inspects"}, "once": False,
                     "effects": [run("second"), *scene_second(lengths)]})
    conditions.append({"id": "condition/again", "subject": "party", "test": ["if score {{score:state/phase}} matches 4"]})
    triggers.append({"id": "trigger/again", "on": {"on": "when", "condition": "condition/again"}, "once": False,
                     "effects": [run("first"), *scene_first()]})
    conditions.append({"id": "condition/served", "subject": "party", "test": ["if score {{score:state/phase}} matches 5"]})
    triggers.append({"id": "trigger/served", "on": {"on": "when", "condition": "condition/served"}, "once": False,
                     "effects": scene_third()})
    triggers.append({"id": "trigger/last-click", "on": {"on": "when", "condition": "condition/last-click"}, "once": False,
                     "effects": [run("strike_click"), say(lines.PURR[0]), sound("entity.cat.purr", 114, 86, 238, 1.0, 0.9, "neutral"),
                                 steps((100, [{"type": "teleport", "from": "party", "to": {"anchor": "anchor/start"}},
                                              *[{"type": "despawn-assembly", "assembly": "assembly/" + r} for r in RIGS],
                                              run("strike"), put("phase", 0), put("watched", 1),
                                              say(t2("Ring the bell to see it again.", "想再看一遍，就敲敲钟。"), "chat")]))]})
    sc.write("strike_click", [f"kill @e[type=minecraft:interaction,tag={sc.S}_click]"])
    save("quests.json", "quests", {
        "state": [{"id": "state/phase", "scope": "party", "initial": 0, "note": "0 before, 1 begun, 4 the table again, 3 she inspects, 5 the main course, 2 the breakfast."},
                  {"id": "state/watched", "scope": "party", "initial": 0, "note": "1 once the scene has been seen."}],
        "conditions": conditions, "triggers": triggers,
        # never spawned: each is here for its face, which ships with its declaration
        "actors": [{"id": f"actor/{w}-{f}", "entity": "minecraft:mannequin", "anchor": "anchor/dark",
                    "skin": {"model": m, "texture_id": f"{w}-{f}"}} for w, m in sc.MODEL.items() for f in ("smiling", "staring")],
        "assemblies": [{"id": "assembly/" + r, "rig": f"rig/{NAME}-{r}", "at": mark(*STAND[r][0]),
                        "facing": STAND[r][1],
                        "initial": c, "seen_from": 96} for r, c in RIGS.items()],
        "quests": [{"id": "quest/watch", "trigger": {"type": "campaign-start"}, "cast": {},
                    "happening": {"verb": "arrives", "text": "The party stands under the square, by a bell."},
                    "objectives": [{"id": "obj/watch", "type": "when", "condition": "condition/watched",
                                    "title": t("Ring the bell", "敲钟"),
                                    "happening": {"verb": "survives", "text": "The party has seen the cat's rescue."}}],
                    "on_objective_complete": {},
                    "on_complete": [{"type": "campaign-complete", "ending": "ending/the-cats-breakfast",
                                     "happening": {"verb": "survives", "text": "The Guest is eaten."}}]}]})
    save("quest-plan.json", "quest-plan", {"finale": "quest/watch", "quests": [
        {"id": "quest/watch", "act": 1, "area": "area/square", "depends_on": [], "mandatory": True, "npcs": [],
         "activity": [], "goal": t("Ring the bell and watch.", "敲钟，然后看。")}]})
    save("npcs.json", "npcs", {"npcs": []})
    save("dialogue.json", "dialogue", {"dialogues": []})
    save("classes.json", "classes", {"classes": [
        {"id": "class/guest", "name": t("A Guest", "客人"), "blurb": t("Nothing to carry. Dinner is served.", "空着手就行。开席了。"),
         "kit": [{"item": "minecraft:bread", "count": 3}]}]})
    save("world.json", "world", {
        "title": t("Hometide: the cat comes", "归潮节：她来了"), "seed": 20261226, "target_minutes": 3, "test_level": True,
        "theme": "One scene: the party is the dinner, and the cat has not been fed.",
        "premise": "A single staged scene, to be watched and watched again.",
        "areas": [{"id": "area/square", "name": t("The Square", "广场"), "prefab": f"prefab/{NAME}-square",
                   "atmosphere": "atmosphere/night"}],
        "time": "midnight", "weather": "clear", "languages": ["zh-cn"],
        "horizon": {"base": "void", "attributes": {"audio/background_music": {}}}, "boundary": {"margin": 8},
        "view_distance": 10, "outro": t("The cat has eaten.", "猫吃过了。"),
        "atmospheres": [
            {"id": "atmosphere/night", "precipitation": "none",
             "attributes": {"visual/sky_color": "#0b1626", "visual/fog_color": "#0d1a26", "visual/fog_start_distance": 30.0,
                            "visual/fog_end_distance": 130.0, "visual/sky_light_color": "#8fb4d8",
                            "visual/sky_light_factor": 0.7, "audio/background_music": {}},
             "tint": {"water": "#05090b", "grass": "#4a4f3a", "foliage": "#3c4030", "dry_foliage": "#4a4432"}},
            {"id": "atmosphere/morning", "precipitation": "none",
             "attributes": {"visual/sky_color": "#8fc4f0", "visual/fog_color": "#f2dcc0", "visual/fog_start_distance": 40.0,
                            "visual/fog_end_distance": 150.0, "audio/background_music": {}},
             "tint": {"water": "#3f76a4", "grass": "#7a8f4a", "foliage": "#6a8040", "dry_foliage": "#8a7a4a"}}]})


def t2(en, zh):
    return (en, zh)
