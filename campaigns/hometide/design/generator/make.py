"""Write the campaign's documents: `python3 make.py`; with `--zh <file>`, also the Chinese for `delvec l10n-apply` (`zh.py`).

One module per package, each answering `part()`; the order here is the order the story is walked in."""
import glob
import json
import os
import re
import shutil
import sys

import cat
import day
import devices
import endings
import guest
import hull
import night
import sail
import site_plan
import story
import tells
import town
import zh
from catscene import scene as breakfast
from dsl import CAMPAIGN, GONE, HERE, as_it_was, save

PARTS = [story, day, cat, night, sail, devices, guest, endings, breakfast, town, tells]
DEVICES = ("triggers", "shops", "waves", "actors", "modes", "state", "conditions", "signs", "loot", "assemblies", "plays", "confirms")


def wardrobe(skins):
    """The festival's skins, for the townsfolk who wear them until they are re-dressed."""
    os.makedirs(os.path.join(CAMPAIGN, "skins"), exist_ok=True)
    for s in sorted(skins):
        shutil.copyfile(os.path.join(site_plan.FESTIVAL, "skins", s + ".png"), os.path.join(CAMPAIGN, "skins", s + ".png"))


def bounded():
    """Every set of bodies a function runs a line for says how many it can be: the game stops a function that costs too much
    part of the way through, and what states no number counts as every body there could be."""
    for path in glob.glob(os.path.join(CAMPAIGN, "content", "function", "**", "*.mcfunction"), recursive=True):
        with open(path) as f:
            for n, line in enumerate(f, 1):
                for sel in re.findall(r"\b(?:as|at) (@e(?:\[[^]]*\])?)", line):
                    assert "limit=" in sel, "%s:%d: %s has no limit" % (path, n, sel)


def write():
    parts = [m.part() for m in PARTS]
    joined = {k: [x for p in parts for x in p.get(k, [])] for k in ("quests", "people", "dialogues", *DEVICES)}
    # The cast ledger: a body's own scenes, and between them whatever its last scene left.
    here = {p["npc"]["id"]: p["here"] for p in joined["people"]}
    rows, quests = joined["quests"], []
    beats = []
    for r in rows:
        cast = {}
        for p in joined["people"]:
            id = p["npc"]["id"]
            opens = p["scenes"].get(r["quest"]["id"][len("quest/"):])
            here[id] = here[id] if opens is None else opens != GONE
            cast[id] = opens if isinstance(opens, list) else as_it_was(p) if here[id] else GONE
        q = dict(r["quest"], cast=cast)
        q["objectives"] = [{k: v for k, v in o.items() if k != "_node"} for o in q["objectives"]]
        beats += [(o["_node"], q["id"], o["id"]) for o in r["quest"]["objectives"]]
        r["plan"]["npcs"] = sorted({o["npc"] for o in q["objectives"] if "npc" in o})
        quests.append(q)
    save("quests.json", "quests", {"quests": quests, "containers": story.CONTAINERS, "guidance": story.GUIDANCE,
                                   **{k: joined[k] for k in DEVICES if joined[k]}})
    save("quest-plan.json", "quest-plan", {"finale": "quest/" + endings.FINALE, "branch_points": endings.branch_points(),
                                           "quests": [r["plan"] for r in rows]})
    save("npcs.json", "npcs", {"npcs": [p["npc"] for p in joined["people"]]})
    wardrobe({p["npc"]["skin"]["texture_id"] for p in joined["people"] if "skin" in p["npc"]})
    save("dialogue.json", "dialogue", {"dialogues": joined["dialogues"]})
    save("classes.json", "classes", story.CLASSES)
    save("world.json", "world", dict(story.WORLD, atmospheres=[*town.SKIES, *cat.SKIES], textures=[*night.TEXTURES, guest.TEXTURE, hull.TEXTURE, cat.TEXTURE]))
    site_plan.write(beats, ["quests.json", "npcs.json"])
    bounded()


if __name__ == "__main__":
    write()
    if sys.argv[1:2] == ["--zh"]:
        with open(sys.argv[2], "w") as f:
            json.dump(zh.table(), f, ensure_ascii=False, indent=1)
