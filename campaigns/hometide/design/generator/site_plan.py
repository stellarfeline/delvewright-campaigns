"""The place: the festival's town. The site documents are the festival's own, read from its campaign and re-addressed to
this one; what its story hung on them is replaced: its beats, its stations and its four hidden places."""
import json, os, re, shutil
import pieces
import cells
import scenes
import table
from marks import MARKS
from dsl import CAMPAIGN, REPO, save

FESTIVAL = os.path.join(REPO, "campaigns", "foot-of-the-mountain")

# What lay under the festival's four hidden hatches has no part in this story: the places are not built, their ways are
# gone from the plan, and the floors over them are whole (`pieces.py`).
UNDER = {"castle-vault", "den-shaft", "den-tunnel", "cat-den", "free-traders-cellar", "nisse-hall"}
RUINED = "the-town-is-a-ruin"


# The one change to the festival's ground. A body that jumps off the hill above the cave track can land in a notch one
# cell wide and never leave it (DW0921, which the festival's own build does not judge: its elytra leave it unjudged).
# The notch's east side is cut down to a step.
NOTCH = {"id": "batch/notch-by-the-cave-track", "area": "area/site", "note": "A way out of a one-cell notch in the rock.", "edits": [
    {"verb": "select", "name": "region/notch-side", "shape": {
        "kind": "box", "frame": {"kind": "anchor-relative", "anchor": "anchor/node-cave-track"},
        "min": [4, 2, -46], "max": [4, 6, -46]}},
    {"verb": "carve", "region": "region/notch-side"}]}

# With the dens gone from under the hill, trees grow over them that the festival never had. A lantern in the shade of
# each, as in the rest of the woods: the party climbs through them at night.
SHADE = ((91, 125, 133), (130, 168, 90), (143, 143, 159), (90, 116, 145), (140, 125, 179), (105, 125, 142), (85, 136, 86),
         (101, 148, 80), (153, 166, 141), (104, 127, 121), (115, 161, 83), (152, 147, 163), (107, 125, 130), (88, 116, 165),
         (138, 135, 167), (102, 131, 118), (141, 145, 153), (152, 169, 95), (138, 151, 136), (149, 137, 171), (162, 166, 77),
         (173, 149, 178), (110, 119, 166), (148, 169, 83), (97, 118, 146), (210, 153, 16), (83, 138, 80), (85, 118, 143),
         (93, 123, 129), (112, 129, 120), (115, 156, 92), (130, 168, 93), (130, 126, 175), (157, 165, 141), (93, 130, 117),
         (108, 128, 133), (151, 163, 147), (152, 147, 164), (175, 161, 170), (211, 147, 11),
         (138, 130, 175), (162, 123, 189), (299, 71, 372))

BRANCH = (177, 143, 2)  # one of the festival's own lanterns lands on a new tree's leaves, which hold nothing up


def lanterns():
    frame, foot = {"kind": "anchor-relative", "anchor": "anchor/fire-castle"}, MARKS["castle"]["fire-castle"][0]
    edits = []
    for n, cell in enumerate(SHADE):
        at = [a - b for a, b in zip(cell, foot)]
        edits += [{"verb": "select", "name": "region/shade-%d" % n, "shape": {"kind": "box", "frame": frame, "min": at, "max": at}},
                  {"verb": "fill", "region": "region/shade-%d" % n, "recipe": {"blocks": [
                      {"block": "minecraft:lantern[hanging=false,waterlogged=false]", "weight": 1.0}]}}]
    at = [a - b for a, b in zip(BRANCH, foot)]
    edits += [{"verb": "select", "name": "region/branch", "shape": {"kind": "box", "frame": frame, "min": at, "max": at}},
              {"verb": "fill", "region": "region/branch", "recipe": {"blocks": [
                  {"block": "minecraft:spruce_log[axis=x]", "weight": 1.0}]}}]
    return {"id": "batch/new-trees-lanterns", "area": "area/site", "note": "A lantern in the shade of each new tree.", "edits": edits}


def lit(batches):
    """The new trees' lanterns, hung in the festival's own batch of woods lanterns. The build judges the light of the finished
    world only; when that is refused it names the first batch whose half-laid world is dark, so read `DW0210 binding`."""
    woods = next(b for b in batches if b["id"] == "batch/woods-lanterns")
    woods["edits"] += lanterns()["edits"]
    return batches


def read(name):
    with open(os.path.join(FESTIVAL, name)) as f:
        return json.load(f)["content"]


def stamped():
    """The batches `make_town.py` worked out: the day's own building at build, and the ruin's districts by effect."""
    with open(os.path.join(cells.SOURCE, "stamps.json")) as f:
        stamps = json.load(f)
    mark = {"castle": ("castle", "fire-castle"), "before-castle": ("castle", "fire-castle"), "later": ("shoals", "later-stand"), "dawn": ("shoals", "dawn-boat")}
    out = []
    for kind, note in (("dress", "What this campaign's day adds."), ("ruin", "The town drowned."), ("sets", "A set an ending shows.")):
        for name, pieces_ in stamps[kind].items():
            place, anchor = mark.get(name, ("quay", "quay-board"))
            out.append(cells.batch("%s-%s" % (kind, name), pieces_, anchor, MARKS[place][anchor][0], note, kind != "dress"))
    return out


def write(beats, documents):
    """`beats`: (node, quest, objective) in the order they are walked;
    `documents`: the story's own files, which name the stations it uses."""
    used = set()
    for name in documents:
        with open(os.path.join(CAMPAIGN, name)) as f:
            used |= set(re.findall(r'"(anchor/[a-z0-9-]+)"', f.read()))
    graph, detail, plan = read("layout-graph.json"), read("detail-plan.json"), read("site-plan.json")
    gone = {"node/" + n for n in UNDER}
    dropped = {e["id"] for e in graph["edges"] if e["class"] == "carry" or e["a"] in gone or e["b"] in gone}
    graph["edges"] = [e for e in graph["edges"] if e["id"] not in dropped]
    graph["nodes"] = [n for n in graph["nodes"] if n["id"] not in gone]
    detail["details"] = [d for d in detail["details"] if d["place"] not in gone]
    plan["boxes"] = [b for b in plan["boxes"] if b["node"] not in gone]
    plan["seams"] = [s for s in plan["seams"] if s["edge"] not in dropped]
    own = pieces.write()
    stations = {s["anchor"] for n in graph["nodes"] for s in n.get("stations", [])}
    for n in graph["nodes"]:
        mine = own.get(n["id"][len("node/"):], [])
        names = {a for a, _ in mine} | {n["id"].replace("node/", "anchor/node-")}
        kept = [s for s in n.pop("stations", []) if s["anchor"] in used and s["anchor"] not in names]
        kept += [{"anchor": a, "kind": "point", "note": note} for a, note in mine if a != n["id"].replace("node/", "anchor/node-")]
        if kept:
            n["stations"] = kept
    for d in detail["details"]:
        place = d["place"][len("node/"):]
        if place in own:
            d["piece"] = "prefab/%s-%s" % (pieces.NEW, place)
            d["anchors"].update({a: a for a, _ in own[place]})
            used |= {a for a, _ in own[place]}
        for e in dropped:
            d["anchors"].pop(e.replace("edge/", "anchor/seam-"), None)
        d["anchors"] = {k: v for k, v in d["anchors"].items() if k in used or k not in stations}
    # the party comes by boat, and Maren meets it on the quay: its way begins there, up the main street
    graph["entry"] = "node/quay"
    way = graph["critical_path"]
    if way[0] == "node/square":
        climb = ["node/quay"] + ["node/%s-%d" % (k, n) for n in range(10, 0, -1) for k in ("street", "flight") if (k, n) != ("street", 10)]
        graph["critical_path"] = climb + way
    for d in detail["details"]:
        d["anchors"].pop("spawn", None)
        if d["place"] == "node/quay":
            d["anchors"]["spawn"] = "anchor/spawn"
    graph["beats"] = [{"node": "node/" + n, "quest": q, "objective": o} for n, q, o in beats]
    save("layout-graph.json", "layout-graph", graph)
    save("detail-plan.json", "detail-plan", detail)
    save("site-plan.json", "site-plan", plan)
    save("geometry-brief.json", "geometry-brief", read("geometry-brief.json"))
    # what the festival builds into its town for good; its festival-night and race batches stay behind
    save("world-edits.json", "world-edits",
         {"batches": lit([b for b in read("world-edits.json")["batches"] if b.get("applied") != "by-effect" and "node-cat-den" not in json.dumps(b)])
          + [NOTCH, table.batch(), *table.by_effect(), *stamped(), scenes.floor_at_sea()]})
    os.makedirs(os.path.join(CAMPAIGN, "terrain"), exist_ok=True)
    shutil.copyfile(os.path.join(FESTIVAL, "terrain", "island.png"), os.path.join(CAMPAIGN, "terrain", "island.png"))
