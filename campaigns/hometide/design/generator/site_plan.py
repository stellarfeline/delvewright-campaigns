"""The place: the festival's town, unchanged. The site documents are the
festival's own, read from its campaign and re-addressed to this one; only what
its story hung on them is replaced: its beats, the stations this story puts
nothing at, and what opens its four hatches."""
import json, os, re, shutil
import pieces
import table
from dsl import CAMPAIGN, REPO, flag, save, scene

FESTIVAL = os.path.join(REPO, "campaigns", "foot-of-the-mountain")

# The four ways down the festival's secrets lie under, each beneath something ordinary: the words no line may say by day,
# and the shot that shows it open (HATCH_SHOTS: from, to, off its seam). This town has no secret there: nobody finds them
# by day, and they lie open once the town is a ruin.
HATCHES = {"castle-vault": ("under the castle yard", [-4, 6, -4], [-2, 4, -1]),
           "apothecary-to-den-shaft": ("under the still room", [0, 2, -4], [1, 1, -2]),
           "merchant-to-free-traders-cellar": ("under the cloth store", [4, 2, -1], [2, 2, -1]),
           "terrace-cottage-to-nisse-hall": ("under the hay bay", [3, 2, 2], [2, 2, 1])}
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
    """The effects that open them, for the beat in which the town falls down. A way the party never saw owes a shot as it
    opens (DW1054): HATCH_SHOTS, the festival's own, until the scene of the ruin is staged and takes them in."""
    steps = []
    for n, (e, (_, *path)) in enumerate(HATCHES.items()):
        seam = {"anchor": "anchor/seam-" + e}
        # one shot after another: 3 s each
        steps.append({"at_ticks": n * 64, "effects": [
            {"type": "open-gate", **seam, "happening": {"verb": "opens", "text": "The ground has fallen in somewhere in town."}},
            {"type": "cutscene", "look_at": seam, "subject": seam, "seconds": 3, "path": [dict(seam, offset=o) for o in path]}]})
    words = [w for w, *_ in HATCHES.values()]
    steps.append({"at_ticks": len(steps) * 64, "effects": [
        scene("town/hatches", "The ground has given way %s and %s." % (", ".join(words[:-1]), words[-1]))]})
    return [flag(RUINED), {"type": "sequence", "steps": steps}]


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
            e["gating"] = {"flags": ["flag/" + RUINED], "learned": "hidden", "secret": [HATCHES[e["id"][len("edge/"):]][0]]}
    # `town.py`'s OUT_OF_THE_VAULT
    graph["edges"].append({"id": "edge/out-of-the-vault", "class": "carry", "a": "node/castle-vault", "b": "node/castle",
                           "one_way": "a-to-b", "gating": {"flags": ["flag/" + RUINED]}})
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
        d["anchors"] = {k: v for k, v in d["anchors"].items() if k in used or k not in stations}
    graph["beats"] = [{"node": "node/" + n, "quest": q, "objective": o} for n, q, o in beats]
    save("layout-graph.json", "layout-graph", graph)
    save("detail-plan.json", "detail-plan", detail)
    save("site-plan.json", "site-plan", read("site-plan.json"))
    save("geometry-brief.json", "geometry-brief", read("geometry-brief.json"))
    # what the festival builds into its town for good; its festival-night and race batches stay behind
    save("world-edits.json", "world-edits",
         {"batches": [b for b in read("world-edits.json")["batches"] if b.get("applied") != "by-effect"] + [NOTCH, table.batch()]})
    os.makedirs(os.path.join(CAMPAIGN, "terrain"), exist_ok=True)
    shutil.copyfile(os.path.join(FESTIVAL, "terrain", "island.png"), os.path.join(CAMPAIGN, "terrain", "island.png"))
