"""The slice's story documents: world, classes, one quest, the fights, the
devices, the choice and the way to play again. English and Chinese."""
import json, os
import stage
from ground import CAMPAIGN, NAME, DSL, save

ZH = {}  # English line -> the Chinese line written for the same moment


def t(en, zh):
    assert ZH.get(en, zh) == zh, en
    ZH[en] = zh
    return en


def ge(state, v):
    return {"op": "at-least", "state": "state/" + state, "value": v}


def eq(state, v):
    return {"op": "equals", "state": "state/" + state, "value": v}


def on(effect, *terms):
    return dict(effect, when={"requires_state": list(terms)})


def put(state, v):
    return {"type": "set-state", "state": "state/" + state, "value": v}


def say(text, style="actionbar"):
    return {"type": "narrate", "style": style, "text": text}


def sound(name, at=None, volume=1.0, pitch=1.0):
    e = {"type": "play-sound", "sound": name, "volume": volume, "pitch": pitch, "category": "block"}
    if at:
        e["at"] = {"at": "anchor", "anchor": at}
    return e


def run(function):
    return {"type": "run", "function": function}


def clip(what, name):
    return {"type": "play-clip", "assembly": "assembly/" + what, "clip": name}


def block(anchor, b):
    return {"type": "set-block", "anchor": "anchor/" + anchor, "block": "minecraft:" + b}


def box(anchor, *half):
    return {"anchor": "anchor/" + anchor, "extent": list(half)}


def steps(*rows):
    at = {}
    for t0, effects in rows:
        at.setdefault(t0, []).extend(effects)
    return {"type": "sequence", "steps": [{"at_ticks": k, "effects": at[k]} for k in sorted(at)]}


def particle(name, anchor, count, spread, speed=0.0, dy=0):
    return {"type": "particle", "particle": "minecraft:" + name, "count": count, "speed": speed,
            "spread": list(spread), "at": {"anchor": "anchor/" + anchor, "offset": [0, dy, 0]}}


# ---- the fights -----------------------------------------------------------

def blank(base, per, hp=20, dmg=5, speed=0.28, see=24):
    return {"entity": "minecraft:zombie", "count": {"base": base, "per_player": per},
            "attributes": {"max_health": hp, "attack_damage": dmg, "movement_speed": speed, "follow_range": see}}


def door(base, per, see=24):
    m = blank(base, per, hp=34, dmg=8, speed=0.24, see=see)
    m["equipment"] = {"main_hand": "minecraft:shield", "off_hand": "minecraft:shield",
                      "chest": "minecraft:iron_chestplate"}
    return m


def thrower(base=1, per=0):
    m = blank(base, per, hp=12, dmg=3, speed=0.0, see=22)
    m["entity"] = "minecraft:drowned"
    m["equipment"] = {"main_hand": "minecraft:trident"}
    return m


WAVES = {
    "mud-1": [blank(2, 1)],
    "mud-2": [blank(5, 2)],
    "wall": [door(4, 1)],
    "wall-behind": [blank(4, 2)],
    "fishmonger-window": [thrower()],
    "tannery-window": [thrower(1, 1)],
    "pack": [blank(8, 3, see=40)],
    "eaves-1": [blank(1, 0)],
    "eaves-2": [blank(1, 1)],
    "eaves-3": [blank(1, 1)],
    "rush-1": [blank(12, 4, see=60)],
    "weaver-window": [thrower()],
    "cottage-window": [thrower()],
    "rush-2-shields": [door(4, 1, see=36)],
    "rush-2": [blank(11, 4, see=36)],
}
# which fights can be standing in which lamp's light, or under which casks
IN_LAMP = {1: ["mud-1", "mud-2"], 2: ["mud-1", "mud-2"], 3: ["wall", "wall-behind", "mud-2"],
           4: ["pack", "wall", "wall-behind"], 5: ["eaves-1", "eaves-2", "eaves-3", "pack", "rush-1"]}
UNDER = {1: ["rush-1", "pack", "eaves-1", "eaves-2", "eaves-3"], 4: ["rush-2", "rush-2-shields", "rush-1"]}
for _n in (2, 3):
    UNDER[_n] = UNDER[1]
for _n in (5, 6):
    UNDER[_n] = UNDER[4]


def strike(waves, amount, kind, where):
    """A blow credited to the player who started it, on every body in the box."""
    return [{"type": "damage", "amount": amount, "damage_type": kind, "by": "actor",
             "audience": {"wave": "wave/" + w}, "in": where} for w in waves]


# a beat: the line that starts it, how near, what it needs, what it sets down
BEATS = [
    ("mud-1", "lamp-1", 5, None, ["mud-1"]),
    ("mud-2", "lamp-2", 7, "mud-1", ["mud-2"]),
    ("wall", "line-wall", 5, None, ["wall", "wall-behind"]),
    ("windows", "line-windows", 5, None, ["fishmonger-window", "tannery-window"]),
    ("pack", "line-pack", 5, None, ["pack"]),
    ("eaves", "line-eaves", 4, None, ["eaves-1", "eaves-2", "eaves-3"]),
    ("stack", "line-stack", 4, None, ["rush-1"]),
    ("upper", "line-upper", 5, None, ["weaver-window", "cottage-window"]),
    ("last", "line-top", 4, None, ["rush-2-shields", "rush-2"]),
]
MUD = {"mud-1", "mud-2"}


def kills():
    """A body put down is counted to the lamp, the cask or the hand that did it."""
    return {"fires": "every-kill", "effects": [
        on(run("by_hand"), eq("blow", 0)),
        on(run("by_lamp"), eq("blow", 1)),
        on(run("by_cask"), eq("blow", 2))]}


# ---- setting the street ----------------------------------------------------

def set_street():
    """Everything back to the way the chosen day left it. Idempotent."""
    out = [{"type": "despawn-wave", "wave": "wave/" + w} for w in WAVES]
    out += [put("beat-" + b[0], 0) for b in BEATS]
    out += [put("standing", 0), put("done", 0), put("blow", 0), run("clear"),
            # The coat everyone fights in: a kit's armour would lie in the pack until worn.
            {"type": "give-effect", "effect": "minecraft:resistance", "seconds": 3600, "amplifier": 0,
             "hide_particles": True}]
    yes, no = eq("prepared", 1), eq("prepared", 0)
    for n in stage.LAMPS:
        out += [on(put(f"lamp-{n}", 1), yes), on(put(f"lamp-{n}", 0), no),
                on(clip(f"lamp-{n}", "hang"), yes), on(clip(f"lamp-{n}", "gone"), no),
                on(block(f"lamp-{n}-light", "light[level=15,waterlogged=false]"), yes),
                on(block(f"lamp-{n}-light", "air"), no)]
    for n in stage.CASKS:
        out += [on(put(f"cask-{n}", 1), yes), on(put(f"cask-{n}", 0), no),
                on(clip(f"cask-{n}", "rest"), yes), on(clip(f"cask-{n}", "gone"), no)]
    return out


def lamp_trigger(n):
    a = f"lamp-{n}"
    half = list(stage.LAMPS[n]["half"])
    where = box(a, *half)

    def burn(amount, kind):
        return [put("blow", 1)] + strike(IN_LAMP[n], amount, kind, where)

    fire = [particle("flame", a, 90, (2.2, 0.3, 2.2), 0.03), particle("lava", a, 12, (2.0, 0.2, 2.0)),
            particle("large_smoke", a, 16, (1.8, 0.6, 1.8), 0.02)]
    rows = [(0, [put(a, 2), clip(a, "fall"), sound("minecraft:block.chain.break", "anchor/" + a, 2.0, 0.7)]),
            (9, [sound("minecraft:block.glass.break", "anchor/" + a, 2.0, 0.6),
                 sound("minecraft:entity.generic.explode", "anchor/" + a, 1.2, 1.3),
                 particle("explosion", a, 4, (1.5, 0.5, 1.5)), *fire] + burn(28, "fire")),
            (10, [put("blow", 0)])]
    for k in range(1, 5):
        rows += [(9 + 20 * k, fire + [sound("minecraft:block.fire.ambient", "anchor/" + a, 1.5)] + burn(6, "fire")),
                 (10 + 20 * k, [put("blow", 0)])]
    rows.append((100, [block(f"{a}-light", "air")]))
    return {"id": f"trigger/pull-{n}", "at": f"anchor/winch-{n}", "on": {"on": "use"}, "once": False,
            "audience": "presser", "requires_state": [eq(a, 1)], "highlight": {"within": 8},
            "prop": {"block": "minecraft:grindstone[face=floor,facing=south]"},
            "answers": {"not_yet": t("A bare winch. No lamp hangs here.", "空绞盘。这儿没挂灯。")},
            "effects": [steps(*rows)]}


def cask_trigger(n):
    a = f"cask-{n}"
    rows = [(0, [put(a, 2), clip(a, "roll"), sound("minecraft:block.wood.break", "anchor/" + a, 2.0, 0.7)])]
    for tick, x, y, z in stage.hits(n):
        r = f"roll-{x}-{z}"
        rows += [(tick, [sound("minecraft:block.barrel.close", "anchor/" + r, 2.0, 0.55),
                         particle("dust_plume", r, 8, (1.0, 0.1, 0.3)),
                         put("blow", 2)] + strike(UNDER[n], 26, "generic", box(r, 1, 1, 1))
                  # No damage type the engine offers knocks a body back, so what lives is
                  # tossed off its feet instead, and lands slow.
                  + [{"type": "give-effect", "effect": "minecraft:" + e, "seconds": s, "amplifier": a, "hide_particles": True,
                      "audience": {"wave": "wave/" + w}, "in": box(r, 1, 1, 1)}
                     for w in UNDER[n] for e, s, a in (("levitation", 1, 3), ("slowness", 4, 6))]),
                 (tick + 1, [put("blow", 0)])]
    end = len(stage.roll(n))
    r = "roll-{}-{}".format(*[(x, z) for _, x, _, z in stage.hits(n)][-1])
    rows.append((end, [sound("minecraft:entity.zombie.break_wooden_door", "anchor/" + r, 1.5, 0.9),
                       run("staves_low" if n <= 3 else "staves_high"),
                       particle("splash", r, 60, (1.5, 0.3, 1.0))]))
    row = {"id": f"trigger/kick-{n}", "at": f"anchor/wedge-{n}", "on": {"on": "use"}, "once": False,
           "audience": "presser", "requires_state": [eq(a, 1)], "highlight": {"within": 8},
           "prop": {"block": "minecraft:spruce_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]"},
           "answers": {"not_yet": t("A wedge, with nothing behind it to let go.", "只有个木楔，后头没酒桶。")},
           "effects": [steps(*rows)]}
    first = stage.CASKS[n]["after"]
    if first:
        row["requires_state"].append(eq(f"cask-{first}", 2))
        row["answers"]["not_yet"] = t("Not this one yet: let the cask in front go first.", "先别动这个，前头那桶还没放。")
    return row


def triggers():
    out = [lamp_trigger(n) for n in stage.LAMPS] + [cask_trigger(n) for n in stage.CASKS]
    slow = [on({"type": "give-effect", "effect": "minecraft:slowness", "seconds": 2, "amplifier": 3,
                "audience": {"wave": "wave/" + w}, "in": box(f"lamp-{n}", *stage.LAMPS[n]["half"])},
               eq(f"lamp-{n}", 1)) for n in stage.LAMPS for w in IN_LAMP[n]]
    out.append({"id": "trigger/lamplight", "on": {"on": "when", "condition": "condition/second"},
                "once": False, "effects": slow})
    for name, line, near, after, waves in BEATS:
        effects = [put("beat-" + name, 1)]
        if name == "mud-1":
            effects.append(run("start"))
        for w in waves:
            effects.append({"type": "spawn-wave", "wave": "wave/" + w,
                            "happening": {"verb": "arrives", "subject": "wave/" + w,
                                          "text": "The Blanks come at the party: " + stage.FIGHTS[w][3] + "."}})
            if w in MUD:
                effects += [run(w.replace("-", "_")),
                            sound("minecraft:block.mud.break", "anchor/" + w, 2.0, 0.6)]
        effects += LINES.get(name, [])
        need = [eq("beat-" + name, 0)] + ([ge("beat-" + after, 1)] if after else [])
        out.append({"id": "trigger/" + name, "at": "anchor/" + line, "on": {"on": "approach", "range": near},
                    "once": False, "requires_state": need, "effects": effects})
    # the last fight is over when every body it set down is
    out.append({"id": "trigger/last-stands", "on": {"on": "when", "condition": "condition/last-stands"},
                "once": False, "effects": [put("standing", 1)]})
    out.append({"id": "trigger/top", "on": {"on": "when", "condition": "condition/last-down"}, "once": False,
                "effects": [put("done", 1), put("standing", 2),
                            say(t("The street is yours", "这条街是你们的了"), "title"),
                            say(t("The end of this piece", "这一段到此为止"), "subtitle"),
                            say(t("What did the work, and how long it took:", "谁出的力，花了多久："), "chat"),
                            run("tally"),
                            say(t("Rest at the fire, or press the board beside it to play the street again.",
                                  "在火边歇歇，或者按一下旁边的牌子，从头再来。"), "chat"),
                            sound("minecraft:block.bell.use", None, 1.0, 0.7)]})
    return out


LINES = {
    "mud-1": [on(say(t("Something is getting up out of the mud. Fight it in the lamplight.",
                       "泥里有东西爬起来了。引到灯底下打。"), "chat"), eq("prepared", 1)),
              on(say(t("Something is getting up out of the mud.", "泥里有东西爬起来了。"), "chat"), eq("prepared", 0))],
    "mud-2": [on(say(t("A crowd of them. The winch drops the lamp, once.", "来了一群。绞盘能放灯，只有一回。"), "chat"),
                 eq("prepared", 1))],
    "wall": [say(t("They have taken the doors off the houses.", "他们把各家的门板都卸下来了。"), "chat")],
    "windows": [say(t("Upstairs windows, both sides. Do not stand still.", "两边楼上窗口都有。别站着不动。"), "chat")],
    "stack": [on(say(t("Behind you, coming up. Kick the wedges out from under the casks!",
                       "后头追上来了！踢开木楔，放酒桶！"), "chat"), eq("prepared", 1)),
              on(say(t("Behind you, coming up.", "后头追上来了。"), "chat"), eq("prepared", 0))],
    "last": [on(say(t("The last of them, all at once. Three casks left.", "最后一拨，全来了。还剩三桶酒。"), "chat"),
                eq("prepared", 1)),
             on(say(t("The last of them, all at once.", "最后一拨，全来了。"), "chat"), eq("prepared", 0))],
}


def board(where):
    again = where == "top"

    def offer(label, tip, prepared):
        effects = [put("prepared", prepared)] + set_street()
        if again:
            effects.append({"type": "teleport", "from": "party", "to": {"anchor": "anchor/start"}})
            effects.append({"type": "set-checkpoint", "anchor": "anchor/start"})
        effects.append(say(t("Lamps are hung and the casks are in place.", "灯挂上了，酒桶也码好了。") if prepared else
                           t("No lamps, no casks. Only what is in your hands.", "没有灯，没有酒桶，只有手里的家伙。"), "chat"))
        return {"label": label, "tooltip": tip, "effects": effects}

    return {"id": f"shop/{where}", "anchor": f"anchor/choose-{where}",
            "title": t("Play it again?", "再来一遍？") if again else t("How did the day go?", "白天忙得怎么样？"),
            "prop": {"block": "minecraft:dark_oak_sign[rotation=0,waterlogged=false]"},
            "highlight": {"within": 12},
            "offers": [
                offer(t("Everything prepared", "全备齐了"),
                      t("All five lamps hung, all six casks at the top of the street.", "五盏灯全挂上，六桶酒全搬到坡上。"), 1),
                offer(t("Nothing prepared", "什么都没备"),
                      t("The day was spent on something else. The same enemies, and no help.",
                        "白天光顾着玩了。敌人一个不少，帮手一样没有。"), 0)]}


def bonfire(where, when=None):
    e = {"type": "bonfire", "anchor": f"anchor/fire-{where}", "on_rest": set_street(),
         "prop": {"block": "minecraft:campfire[facing=south,lit=true,signal_fire=false,waterlogged=false]"},
         "highlight": {"within": 6}, "prompt": t("Fire", "篝火"),
         "rest_label": t("Rest", "歇一会儿"),
         "rest_tooltip": t("Heals you. The lamps, the casks and the Blanks all come back.", "回满血。灯、酒桶、空脸也都回来。"),
         "save_label": t("Only remember this fire", "只记住这堆火")}
    if when:
        e["when"] = {"requires_state": when}
        e["answers"] = {"not_yet": t("Not while they are still coming up the street.", "他们还在往上冲，没工夫歇。")}
    return e


def write():
    states = [("prepared", 1, "Whether the day's work was done: 1 everything, 0 nothing."),
              ("blow", 0, "What is dealing the blow this tick: 0 a hand, 1 a lamp, 2 a cask."),
              ("standing", 0, "The last fight: 0 not set down, 1 standing, 2 down."),
              ("begun", 0, "1 once the slice has been set up."),
              ("done", 0, "1 once the street has been taken.")]
    states += [(f"lamp-{n}", 1, "0 never hung, 1 lit, 2 pulled down.") for n in stage.LAMPS]
    states += [(f"cask-{n}", 1, "0 never brought, 1 wedged, 2 rolled.") for n in stage.CASKS]
    states += [("beat-" + b[0], 0, "1 once this fight has been set down.") for b in BEATS]
    decl = [{"id": "state/" + s, "scope": "party", "initial": v, "note": n} for s, v, n in states]
    for s, w in (("left-shields", "rush-2-shields"), ("left-rush", "rush-2")):
        decl.append({"id": "state/" + s, "scope": "party", "note": "Bodies of the last fight still standing.",
                     "counts": {"of": {"wave": "wave/" + w}, "region": box("roll-122-292", 60, 30, 64)}})

    def score(s, m):
        return "score {{score:state/%s}} matches %s" % (s, m)

    conditions = [
        {"id": "condition/not-begun", "subject": "party", "test": ["if " + score("begun", "0")]},
        {"id": "condition/taken", "subject": "party", "test": ["if " + score("done", "1")]},
        {"id": "condition/second", "subject": "party", "test": ["if score second tms.clock matches 1"],
         "note": "The lamplight's beat: content/function/clock turns it over twice a second."},
        {"id": "condition/last-stands", "subject": "party",
         "test": ["if " + score("beat-last", "1"), "if " + score("left-rush", "1.."), "if " + score("standing", "0")]},
        {"id": "condition/last-down", "subject": "party",
         "test": ["if " + score("standing", "1"), "if " + score("left-rush", "0"), "if " + score("left-shields", "0")]}]

    assemblies = []
    for n, l in stage.LAMPS.items():
        assemblies.append({"id": f"assembly/lamp-{n}", "rig": f"rig/{NAME}-lamp", "initial": "hang",
                           "at": {"anchor": f"anchor/lamp-{n}"}, "seen_from": 96})
    for n in stage.CASKS:
        assemblies.append({"id": f"assembly/cask-{n}", "rig": f"rig/{NAME}-cask-{n}", "initial": "rest",
                           "at": {"anchor": f"anchor/cask-{n}"}, "seen_from": 96})

    waves = []
    for w, mobs in WAVES.items():
        waves.append({"id": "wave/" + w, "anchor": "anchor/" + w, "mobs": mobs, "tier": "ordinary",
                      "on_kill": kills()})

    save("quests.json", "quests", {
        "containers": {"decoration_notice": {
            "style": "actionbar", "sound": "minecraft:block.barrel.close",
            "text": t("Empty. The water had it long ago.", "空的。早让水泡没了。")}},
        "assemblies": assemblies, "conditions": conditions, "state": decl, "waves": waves,
        "triggers": triggers(), "shops": [board("quay"), board("top")],
        "quests": [{
            "id": "quest/up-the-street", "trigger": {"type": "campaign-start"}, "cast": {},
            "happening": {"verb": "arrives", "text": "The party wakes on the ruined quay under the town, at night."},
            "objectives": [{
                "id": "obj/set-out", "type": "reach-anchor", "anchor": "anchor/line-quay-foot", "radius": 2,
                "title": t("Go to the foot of the street", "到大街口去"),
                "hint": t("First press the board by the fire: everything prepared, or nothing.",
                          "先按火堆边的牌子选一个：全备齐了，还是什么都没备。"),
                "happening": {"verb": "arrives", "text": "The party comes to the foot of the ruined street."}}, {
                "after": ["obj/set-out"], "id": "obj/climb", "type": "reach-anchor", "anchor": "anchor/line-top",
                "radius": 3,
                "title": t("Fight your way up the street", "一路打上大街"),
                "happening": {"verb": "arrives", "text": "The party reaches the head of the street."}}, {
                "after": ["obj/climb"], "id": "obj/last", "type": "when", "condition": "condition/taken",
                "title": t("Put down the last of them", "收拾掉最后一拨"),
                "happening": {"verb": "survives", "text": "The last of the Blanks go down."}}, {
                "after": ["obj/last"],
                "id": "obj/reach-the-top", "type": "reach-anchor", "anchor": "anchor/fire-top", "radius": 3,
                "title": t("Go to the fire at the top", "到坡顶的火堆去"),
                "happening": {"verb": "survives", "text": "The party holds the head of the street."}}],
            "on_objective_complete": {},
            "on_complete": [bonfire("top"), {"type": "campaign-complete", "ending": "ending/the-street-is-taken",
                                             "happening": {"verb": "survives",
                                                           "text": "The street is taken, for tonight."}}]}],
    })
    # what the start of the quest runs
    path = os.path.join(CAMPAIGN, "quests.json")
    doc = json.load(open(path))
    doc["content"]["triggers"].insert(0, {
        "id": "trigger/begin", "on": {"on": "when", "condition": "condition/not-begun"}, "once": True,
        "effects": [put("begun", 1), run("clear"), run("clock")]
        + [{"type": "spawn-assembly", "assembly": a["id"]} for a in assemblies]
        + set_street() + [bonfire("quay")]})
    with open(path, "w") as f:
        json.dump(doc, f, indent=2, sort_keys=True, ensure_ascii=False)
        f.write("\n")

    save("world.json", "world", {
        "title": t("Under Kelderby: the Street", "窖湾楼下：大街"), "areas": [], "seed": 20261226, "target_minutes": 10,
        "theme": "The festival's main street, ruined, at night, under the town: a fight uphill with what the day set out.",
        "premise": "A look at two fights: the ruined quay and the main street, with the lamps and casks the day "
                   "prepared, or with nothing.",
        "test_level": True, "difficulty": "normal", "time": {"moon": "high", "phase": "waning-crescent"}, "weather": "clear",
        "languages": ["zh-cn"], "horizon": {"base": "ocean", "attributes": {"audio/background_music": {}}},
        "boundary": {"margin": 8}, "view_distance": 12,
        "outro": t("The street is quiet. For now.", "街上静了。眼下是。"),
        "atmospheres": [{
            "id": "atmosphere/drowned", "precipitation": "none",
            "attributes": {"visual/sky_color": "#0a1420", "visual/fog_color": "#0c1a22",
                           "visual/fog_start_distance": 18.0, "visual/fog_end_distance": 110.0,
                           "visual/sky_light_color": "#8fb4c8", "visual/sky_light_factor": 0.42,
                           "visual/star_brightness": 0.0, "visual/water_fog_color": "#020405",
                           "audio/background_music": {}},
            "tint": {"water": "#05090b", "grass": "#4a4f3a", "foliage": "#3c4030", "dry_foliage": "#4a4432"}}],
        "textures": [
            {"id": "blank", "replaces": "minecraft:entity/zombie/zombie",
             "license": {"source": "original", "spdx": "original",
                         "note": "Original 64x64 skin written by design/generator/skins.py: wet clay, no face."}},
            {"id": "blank-thrower", "replaces": "minecraft:entity/zombie/drowned",
             "license": {"source": "original", "spdx": "original",
                         "note": "Original 64x64 skin written by design/generator/skins.py: wet clay, no face."}},
            {"id": "blank-weed", "replaces": "minecraft:entity/zombie/drowned_outer_layer",
             "license": {"source": "original", "spdx": "original",
                         "note": "Original 64x64 overlay written by design/generator/skins.py: strands of weed."}},
            {"id": "house-door", "replaces": "minecraft:entity/shield_base_nopattern",
             "license": {"source": "original", "spdx": "original",
                         "note": "Original 64x64 shield skin written by design/generator/skins.py: a plank door."}}]})
    save("npcs.json", "npcs", {"npcs": []})
    save("dialogue.json", "dialogue", {"dialogues": []})
    flask = {"item": "minecraft:potion", "count": 4, "flask": True, "name": t("Lamp-oil Cordial", "灯油甜酒"),
             "contents": {"potion": "minecraft:strong_healing"}}
    save("classes.json", "classes", {"classes": [
        {"id": "class/lamplighter", "name": t("The Lamplighter", "点灯的"),
         "blurb": t("A long spear. Keeps them at arm's length, and pushes them back under the lamps.",
                    "长矛。够得远，能把它们顶回灯底下。"),
         "kit": [{"item": "minecraft:iron_spear", "name": t("Lamp Spear", "挑灯长矛"),
                  "enchantments": {"minecraft:knockback": 1, "minecraft:sharpness": 1}}, flask]},
        {"id": "class/cook", "name": t("The Cook", "掌勺的"),
         "blurb": t("A big knife and a shield. Stands in the middle and does not move.",
                    "大菜刀配盾牌。往中间一站，谁也推不动。"),
         "kit": [{"item": "minecraft:iron_sword", "name": t("Cook's Knife", "大菜刀"),
                  "enchantments": {"minecraft:sharpness": 1}},
                 {"item": "minecraft:shield", "name": t("Pot Lid", "锅盖"),
                  "components": {"base_color": "red"}}, flask]}]})
    save("quest-plan.json", "quest-plan", {"finale": "quest/up-the-street", "quests": [
        {"id": "quest/up-the-street", "act": 1, "area": "area/site", "depends_on": [], "mandatory": True, "npcs": [],
         "activity": ["reach"], "goal": t("Fight from the ruined quay up the main street to the fire at its head.",
                                         "从破码头一路打上大街，打到坡顶的火堆。")}]})

    fn = os.path.join(CAMPAIGN, "content", "function")
    os.makedirs(fn, exist_ok=True)
    with open(os.path.join(fn, "clock.mcfunction"), "w") as f:
        f.write("""# The slice's one clock, every ten ticks: it turns the lamplight's beat over and
# counts the run's half seconds while the run is timed.
scoreboard objectives add tms.clock dummy
execute store success score second tms.clock unless score second tms.clock matches 1
execute if score timed tms.clock matches 1 run scoreboard players add halves tms.clock 1
schedule function {{own:clock}} 10t
""")
    with open(os.path.join(fn, "tally.mcfunction"), "w") as f:
        f.write("""# The run's numbers. The words are the game's own names, so each client reads them
# in its own language.
scoreboard players set timed tms.clock 0
scoreboard players operation min tms.clock = halves tms.clock
scoreboard players set c120 tms.clock 120
scoreboard players set c2 tms.clock 2
scoreboard players operation sec tms.clock = halves tms.clock
scoreboard players operation min tms.clock /= c120 tms.clock
scoreboard players operation sec tms.clock %= c120 tms.clock
scoreboard players operation sec tms.clock /= c2 tms.clock
tellraw @a [{"text":"  "},{"translate":"block.minecraft.lantern","color":"gold"},{"text":"  "},{"score":{"name":"lamp","objective":"tms.clock"}},{"text":"     "},{"translate":"block.minecraft.barrel","color":"gold"},{"text":"  "},{"score":{"name":"cask","objective":"tms.clock"}},{"text":"     "},{"translate":"item.minecraft.iron_sword","color":"gold"},{"text":"  "},{"score":{"name":"hand","objective":"tms.clock"}},{"text":"     "},{"translate":"item.minecraft.clock","color":"gold"},{"text":"  "},{"score":{"name":"min","objective":"tms.clock"}},{"text":" : "},{"score":{"name":"sec","objective":"tms.clock"}}]
""")
    small = {
        "start": "scoreboard players set halves tms.clock 0\nscoreboard players set timed tms.clock 1\n",
        "clear": "scoreboard objectives add tms.clock dummy\n" + "".join(
            f"scoreboard players set {k} tms.clock 0\n" for k in ("timed", "halves", "lamp", "cask", "hand")),
    }
    for w in ("lamp", "cask", "hand"):
        small[f"by_{w}"] = f"scoreboard players add {w} tms.clock 1\n"
    burst = "particle minecraft:block{block_state:\"minecraft:%s\"} {{pos:anchor/%s}} %s 0.05 %d force\n"
    for w in sorted(MUD):
        small[w.replace("-", "_")] = burst % ("mud", w, "3 0.5 1.5", 140)
    for name, n in (("staves_low", 3), ("staves_high", 6)):
        _, x, _, z = stage.hits(n)[-1]
        small[name] = burst % ("barrel", f"roll-{x}-{z}", "1.4 0.7 0.7", 140)
    for name, text in small.items():
        with open(os.path.join(fn, name + ".mcfunction"), "w") as f:
            f.write(text)
