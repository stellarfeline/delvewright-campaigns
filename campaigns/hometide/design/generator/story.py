"""The smallest story that asks the three questions the campaign rests on."""
import site_plan
from dsl import *

ENDINGS = {1: "slipping-away", 2: "dinner-is-served", 3: "a-chair-at-the-table", 4: "the-cats-breakfast"}


BAD = (1, 3, 2)  # The first is the one the main line pays with.


def ending(n, at, needs):
    """A bad ending's scene: the party has seen it, and it is the last one seen."""
    return {"id": "trigger/" + ENDINGS[n], "at": "anchor/" + at, "on": {"on": "use"}, "once": False,
            "prop": prop("oak_sign[rotation=0,waterlogged=false]"),
            "answers": {"not_yet": "Not yet."}, **gate(needs),
            "effects": [flag("seen-" + ENDINGS[n]), put("last-seen", n)]}


def closing(n):
    """The flag the act that ends the evening on ending `n` leaves."""
    return "she-came" if n == 4 else "closed-on-" + ENDINGS[n]


def branch(last, *before):
    """The run that sees the endings `before`, goes back each time, and closes on `last`."""
    seen = [n for n in (*before, last) if n != 4]
    return {"id": "branch/" + "-then-".join(ENDINGS[n] for n in (*before, last)), "leads_to": "ending/" + ENDINGS[last],
            "flags": ["flag/seen-" + ENDINGS[n] for n in seen] + ["flag/" + closing(last)]}


def write():
    # One line to the player: the offer of the ending seen last is the one shown.
    fire = {"id": "shop/fire", "anchor": "anchor/finish-1", "title": "Maren's Guest List",
            "prop": prop("oak_sign[rotation=0,waterlogged=false]"),
            "offers": [{"label": "Call it a night", **gate(["seen-" + ENDINGS[n]], state=[eq("last-seen", n)]),
                        "effects": [when(flag(f), ["seen-" + ENDINGS[n]]) for f in (closing(n), "evening-over")]}
                       for n in BAD]}
    quests = [
        {"id": "quest/arrive", "trigger": after(None), "cast": {}, "happening": beat("arrives", "The party lands."),
         "objectives": [{"id": "obj/land", "type": "reach-anchor", "anchor": "anchor/node-quay", "radius": 3,
                         "title": "Go to the quay", "happening": beat("arrives", "On the quay.")}],
         "on_complete": []},
        {"id": "quest/the-sheet", "trigger": after("arrive"), "cast": {}, "happening": beat("opens", "A sheet in the sun."),
         "objectives": [{"id": "obj/take-the-sheet", "type": "interact", "anchor": "anchor/cat-dish-1",
                         "announcement": "hidden", "compass": "hidden", "title": "Take down the sheet",
                         "prop": prop("white_wool"), **gate(forbids=["feast-begun"]),
                         "answers": {"not_yet": "A sheet.", "done": "A bare line."},
                         "happening": beat("loses", "The sheet comes down.", "item/sheet")}],
         "on_complete": [flag("sheet-down")]},
        {"id": "quest/lamp", "trigger": after("arrive"), "cast": {}, "happening": beat("opens", "The first lamp."),
         "objectives": [{"id": "obj/hang-the-lamp", "type": "interact", "anchor": "anchor/stage",
                         "title": "Use the winch", "hint": "On the stage.", "prop": prop("oak_stairs"),
                         "answers": {"not_yet": "Not yet.", "done": "It hangs."},
                         "happening": beat("opens", "The first lamp is hung.")}], "on_complete": []},
        {"id": "quest/feast", "trigger": after("lamp"), "cast": {}, "happening": beat("opens", "Supper."),
         "objectives": [{"id": "obj/sit-down", "type": "interact", "anchor": "anchor/cake-table",
                         "title": "Use the bench", "hint": "On the square.", "prop": prop("oak_stairs"),
                         "answers": {"not_yet": "Not laid yet.", "done": "Supper is over."},
                         "happening": beat("opens", "Supper begins.")}],
         "on_objective_complete": {"obj/sit-down": [flag("feast-begun"), *site_plan.hatches_open()]}, "on_complete": []},
        {"id": "quest/evening", "trigger": after("feast"), "cast": {}, "happening": beat("opens", "The night."),
         "objectives": [{"id": "obj/call-it-a-night", "type": "when", "condition": "condition/evening-over",
                         "title": "Call it a night", "hint": "At the fire.",
                         "happening": beat("survives", "The evening is over.")}],
         "on_complete": [when({"type": "campaign-complete", "ending": "ending/" + slug,
                               "happening": beat("survives", slug)}, [closing(n)])
                         for n, slug in ENDINGS.items()]}]
    save("quests.json", "quests", {
        "state": [{"id": "state/last-seen", "scope": "party", "initial": 0, "note": "The bad ending seen last."}],
        "conditions": [{"id": "condition/evening-over", "subject": "party", "test": [flag_set("evening-over")]}],
        "triggers": [*(ending(n, "finish-%d" % (n + 1), ["feast-begun"]) for n in BAD),
                     dict(ending(4, "finish-7", ["feast-begun", "sheet-down"]),
                          effects=[flag("she-came"), flag("evening-over")])],
        "shops": [fire], "quests": quests,
        "containers": {"decoration_notice": {"style": "chat", "text": "The barrels, crates and cupboards of the town hold their owners' goods."}}})
    acts = {"arrive": ["reach"], "the-sheet": ["use"], "lamp": ["use"], "feast": ["use"], "evening": []}
    needs = {"arrive": [], "the-sheet": ["quest/arrive"], "lamp": ["quest/arrive"], "feast": ["quest/lamp"], "evening": ["quest/feast"]}
    save("quest-plan.json", "quest-plan", {
        "finale": "quest/evening",
        "branch_points": [{"id": "branch-point/the-night", "opens_at": "quest/evening",
                           "forks_on": ["flag/seen-" + ENDINGS[n] for n in BAD] + ["flag/" + closing(n) for n in ENDINGS],
                           "branches": [branch(1), branch(3, 1), branch(2, 1), branch(4, 1)]}],
        "quests": [{"id": "quest/" + q, "act": 1, "area": "area/site", "depends_on": needs[q], "npcs": [],
                    "mandatory": q != "the-sheet", "activity": acts[q], "goal": "The smallest story: " + q + "."}
                   for q in acts]})
    save("npcs.json", "npcs", {"npcs": []})
    save("dialogue.json", "dialogue", {"dialogues": []})
    save("classes.json", "classes", {"classes": [{"id": "class/guest", "name": "A Guest", "blurb": "Bread for the road.",
                                                  "kit": [{"item": "minecraft:bread", "count": 6}]}]})
    save("world.json", "world", {
        "title": "Hometide", "areas": [], "seed": 20261226, "target_minutes": 150, "languages": [],
        "theme": "A cheerful harbour town on the day of its yearly homecoming.",
        "premise": "A day of helping out, and a supper.", "time": {"daytime": 1000}, "weather": "clear",
        "horizon": {"base": "ocean", "attributes": {"audio/background_music": {}}}, "boundary": {"margin": 8},
        "view_distance": 30})
    site_plan.write([("quay", "arrive", "land"), ("pond", "the-sheet", "take-the-sheet"),
                     ("square", "lamp", "hang-the-lamp"), ("square", "feast", "sit-down"), ("quay", "evening", "call-it-a-night")],
                    ["quests.json", "npcs.json"])
