"""The place: the festival's town, unchanged. The site documents are the
festival's own, read from its campaign and re-addressed to this one; only what
its story hung on them is replaced: its beats, the stations this story puts
nothing at, and what opens its four hatches."""
import json, os, re, shutil
from dsl import CAMPAIGN, REPO, flag, save, say

FESTIVAL = os.path.join(REPO, "campaigns", "foot-of-the-mountain")

# The four hatches the festival's secrets lie under. This town has no secret
# there: they are shut by day, and lie open once the town is a ruin.
HATCHES = {"castle-vault": "castle-vault", "apothecary-to-den-shaft": "den-shaft",
           "merchant-to-free-traders-cellar": "free-traders-cellar", "terrace-cottage-to-nisse-hall": "nisse-hall"}
RUINED = "the-town-is-a-ruin"


# The one change to the festival's ground. A body that jumps off the hill above the cave track can land in a notch one
# cell wide and never leave it (DW0921, which the festival's own build does not judge: its elytra leave it unjudged).
# The notch's east side is cut down to a step.
NOTCH = {"id": "batch/notch-by-the-cave-track", "area": "area/site", "note": "A way out of a one-cell notch in the rock.", "edits": [
    {"verb": "select", "name": "region/notch-side", "shape": {
        "kind": "box", "frame": {"kind": "anchor-relative", "anchor": "anchor/node-cave-track"},
        "min": [4, 2, -46], "max": [4, 6, -46]}},
    {"verb": "carve", "region": "region/notch-side"}]}


def read(name):
    with open(os.path.join(FESTIVAL, name)) as f:
        return json.load(f)["content"]


def hatches_open():
    """The effects that open them, for the beat in which the town falls down."""
    return [flag(RUINED)] + [{"type": "open-gate", "anchor": "anchor/seam-" + e,
                              "happening": {"verb": "opens", "text": "A hatch in the ruined town has fallen in."}}
                             for e in HATCHES]


def hatches_shut():
    """What a press on each says while it is shut: only that."""
    return [{"id": "trigger/shut-" + e, "at": "anchor/seam-" + e, "on": {"on": "use"}, "once": False, "audience": "presser",
             "serves": {"gate": "anchor/seam-" + e},
             "effects": [say("An old iron hatch, rusted shut.", "actionbar")]} for e in HATCHES]


def write(beats, documents):
    """`beats`: (node, quest, objective) in the order they are walked;
    `documents`: the story's own files, which name the stations it uses."""
    used = set()
    for name in documents:
        with open(os.path.join(CAMPAIGN, name)) as f:
            used |= set(re.findall(r'"(anchor/[a-z0-9-]+)"', f.read()))
    graph, detail = read("layout-graph.json"), read("detail-plan.json")
    graph["edges"] = [e for e in graph["edges"] if e["class"] != "carry"]
    for e in graph["edges"]:
        if "gating" in e:
            e["gating"] = {"flags": ["flag/" + RUINED], "learned": "told"}
    # `town.py`'s OUT_OF_THE_VAULT
    graph["edges"].append({"id": "edge/out-of-the-vault", "class": "carry", "a": "node/castle-vault", "b": "node/castle",
                           "one_way": "a-to-b", "gating": {"flags": ["flag/" + RUINED]}})
    stations = {s["anchor"] for n in graph["nodes"] for s in n.get("stations", [])}
    for n in graph["nodes"]:
        kept = [s for s in n.pop("stations", []) if s["anchor"] in used]
        if kept:
            n["stations"] = kept
    for d in detail["details"]:
        d["anchors"] = {k: v for k, v in d["anchors"].items() if k in used or k not in stations}
    graph["beats"] = [{"node": "node/" + n, "quest": q, "objective": o} for n, q, o in beats]
    save("layout-graph.json", "layout-graph", graph)
    save("detail-plan.json", "detail-plan", detail)
    save("site-plan.json", "site-plan", read("site-plan.json"))
    save("geometry-brief.json", "geometry-brief", read("geometry-brief.json"))
    # what the festival builds into its town for good; its festival-night and race batches stay behind
    save("world-edits.json", "world-edits",
         {"batches": [b for b in read("world-edits.json")["batches"] if b.get("applied") != "by-effect"] + [NOTCH]})
    os.makedirs(os.path.join(CAMPAIGN, "terrain"), exist_ok=True)
    shutil.copyfile(os.path.join(FESTIVAL, "terrain", "island.png"), os.path.join(CAMPAIGN, "terrain", "island.png"))
