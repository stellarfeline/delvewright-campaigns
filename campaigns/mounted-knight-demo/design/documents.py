"""The stage documents of the field: one camp, one fire, one wide field, and nothing to do but fight."""
import json
import os

NAME = "mounted-knight-demo"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIELD, CAMP, NOOK = 120, 9, 5   # blocks across, each square; the camp lies against the field's north side, since a player who joins looks south, the fire and the bell each in a nook beside it
MARGIN = 72                    # ground laid beyond them, to be seen and not reached
ARENA = "anchor/node-field"
CAMPED = "anchor/node-camp"
FIRE = "anchor/node-fire"
BELL = "anchor/node-bell"


def write(name, content):
    with open(os.path.join(ROOT, name + ".json"), "w") as f:
        json.dump({"campaign_id": NAME, "content": content, "dsl_version": "0.96.0", "stage": name}, f, indent=2, sort_keys=True, ensure_ascii=False)
        f.write("\n")


def run(function):
    return {"type": "run", "function": function}


def when(condition, effects, **more):
    return {"id": "trigger/" + condition, "on": {"on": "when", "condition": "condition/" + condition}, "once": False, "effects": effects, **more}


def flat(w, d):
    return [w, d]


def documents(n, wounds, textures):
    """`n` is the table of numbers; `wounds` every size of wound the knight deals."""
    side = FIELD + 2 * MARGIN
    deep = FIELD + 1 + CAMP + 2 * MARGIN
    write("world", {
        "title": "The Mounted Knight", "theme": "One knight on one field.",
        "premise": "A knight rides an empty field. There is a fire, a sword, and as many tries as you like.",
        "outro": "You leave him the field.", "seed": 20261231, "target_minutes": 10, "areas": [], "test_level": True, "languages": [],
        "time": "day", "weather": "clear", "difficulty": "normal", "horizon": {"base": "void", "attributes": {"audio/background_music": {}}},
        "boundary": {"margin": 2, "message": "There is nothing out there. The field is behind you."}, "view_distance": 10, "require_resource_pack": False,
        "textures": textures})
    write("npcs", {"npcs": []})
    write("dialogue", {"dialogues": []})
    write("classes", {"classes": [{"id": "class/fighter", "name": "Fighter", "blurb": "A sword, a shield, a bow, and something for the pain.", "kit": n.KIT}]})
    write("geometry-brief", {"facts": [{"id": "fact/across", "note": "Ground laid, west to east.", "unit": "blocks", "value": side}]})
    write("layout-graph", {
        "entry": "node/camp", "goal": "node/bell", "critical_path": ["node/camp", "node/bell"],
        "beats": [{"node": "node/bell", "objective": "obj/enough", "quest": "quest/the-field"}],
        "nodes": [
            {"id": "node/camp", "intent": "rest", "note": "Trodden grass between a fire and a bell."},
            {"id": "node/fire", "intent": "rest", "note": "The fire."},
            {"id": "node/bell", "intent": "leave", "note": "The bell that ends the visit."},
            {"id": "node/field", "intent": "arena", "note": "Wide, flat, empty grass, ridden by one knight."}],
        "edges": [{"id": "edge/onto-the-field", "a": "node/camp", "b": "node/field", "class": "walk"},
                  {"id": "edge/to-the-fire", "a": "node/camp", "b": "node/fire", "class": "walk"},
                  {"id": "edge/to-the-bell", "a": "node/camp", "b": "node/bell", "class": "walk"}]})
    write("site-plan", {
        "region": {"min": [0, 60, 0], "extent": [side, 40, deep]},
        "datums": [{"id": "datum/grass", "y": 64, "note": "What everybody stands on."}],
        "fill": {"kind": "open", "terrain": {"kind": "flat", "datum": "datum/grass"}, "surface": "minecraft:grass_block", "below": "minecraft:dirt",
                 "strata": [{"when": {"patch": {"scale": 6, "min": 700, "salt": 3}}, "surface": "minecraft:coarse_dirt", "below": "minecraft:dirt"},
                            {"when": {"patch": {"scale": 9, "min": 690, "salt": 8}}, "surface": "minecraft:moss_block", "below": "minecraft:dirt"}]},
        "boxes": [
            {"node": "node/field", "extent": [FIELD, FIELD], "min": [MARGIN, MARGIN], "floor": {"datum": "datum/grass"}, "ceiling": {"open": 12}},
            {"node": "node/camp", "extent": [CAMP, CAMP], "floor": {"datum": "datum/grass"}, "ceiling": {"open": 12}},
            *({"node": n, "extent": [NOOK, NOOK], "floor": {"datum": "datum/grass"}, "ceiling": {"open": 12}} for n in ("node/fire", "node/bell"))],
        "seams": [{"edge": "edge/onto-the-field", "face": "south", "form": "open grass", "contact": {}, "at": 0, "meets": (FIELD - CAMP) // 2},
                  {"edge": "edge/to-the-fire", "face": "west", "form": "open grass", "contact": {}, "at": 2, "meets": 0},
                  {"edge": "edge/to-the-bell", "face": "east", "form": "open grass", "contact": {}, "at": 2, "meets": 0}],
        "identities": [{"fact": "fact/across", "cmp": "eq", "measure": {"of": "region-extent", "axis": "x"}}],
        "lighting": {"fixture": "torch", "min_light": 1}, "sightlines": [], "views": [], "volumes": []})
    write("quest-plan", {"finale": "quest/the-field", "quests": [
        {"id": "quest/the-field", "act": 1, "area": "area/site", "activity": ["use"], "depends_on": [], "mandatory": True, "npcs": [],
         "goal": "Fight the knight as often as you like, and ring the bell when you have had enough."}]})
    write("quests", {
        "quests": [{
            "id": "quest/the-field", "trigger": {"type": "campaign-start"}, "cast": {},
            "happening": {"verb": "arrives", "text": "Somebody sits down by the fire at the edge of the field."},
            "objectives": [{"id": "obj/enough", "type": "interact", "anchor": BELL, "title": "The Mounted Knight",
                            "hint": "He rides the field. The fire makes you, and him, whole again. The bell ends the visit.",
                            "prop": {"block": "minecraft:bell[attachment=floor,facing=east,powered=false]"},
                            "answers": {"done": "It has been rung.", "not_yet": "Not yet."},
                            "happening": {"verb": "opens", "subject": BELL, "text": "Somebody rings the bell and leaves the field."}}],
            "on_complete": [{"type": "campaign-complete", "happening": {"verb": "departs", "text": "Somebody leaves the field to its knight."}}]}],
        "conditions": [
            {"id": "condition/somebody-is-here", "subject": "party", "test": ["if entity @a[gamemode=adventure]"]},
            *({"id": "condition/wound-%d" % i, "subject": "player", "test": ["if score @s kd_wound matches %d" % i],
               "note": "A blow of the knight's has just reached this player."} for i in wounds if i)],
        "triggers": [
            {**when("somebody-is-here", [
                {"type": "bonfire", "anchor": FIRE, "prompt": "Rest", "rest_label": "Rest", "save_label": "Leave it",
                 "rest_tooltip": "You are whole again, your flask is full, and he is back at his beat.", "save_tooltip": "Nothing changes.",
                 "prop": {"block": "minecraft:campfire[facing=north,lit=true,signal_fire=false,waterlogged=false]"},
                 "answers": {"not_yet": "The fire is still catching."}, "on_rest": [run("knight/fresh")]},
                run("knight/fresh")]), "once": True},
            {"id": "trigger/everybody-fell", "on": {"on": "wipe"}, "once": False, "effects": [run("knight/fresh")]},
            *(when("wound-%d" % i, [{"type": "damage", "amount": i, "damage_type": "generic"}], audience="presser") for i in wounds if i)]})
