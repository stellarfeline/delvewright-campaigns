"""The street this slice is played on: which of the festival's places it keeps.

Every plane, extent and seam is the festival's own, read from its documents, so
the ruin stands cell for cell where the festival's street stands. The square,
the lanes and the rest of the town are left out.
"""
import json, os, struct, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
CAMPAIGN = os.path.normpath(os.path.join(HERE, "..", ".."))
ROOT = os.path.normpath(os.path.join(CAMPAIGN, "..", ".."))
FESTIVAL = os.path.join(ROOT, "campaigns", "foot-of-the-mountain")
PREFABS = os.path.join(ROOT, "prefabs")
NAME = "town-mirror-slice"
DSL = "0.94.0"

WAY = ["quay"]
for i in range(9, 0, -1):
    WAY += [f"flight-{i + 1}", f"street-{i}"]
PLOTS = ["netloft", "fishmonger", "tannery", "chandler", "cooper", "smithy", "goat-pen",
         "townhall", "tavern", "weaver", "cottages", "merchant", "bakery", "apothecary"]
PLACES = WAY + PLOTS

# The quay is cut to 46 columns and carries the mud the tide left against it.
QUAY_X, QUAY_DX, QUAY_DZ = 99, 46, 22
FESTIVAL_QUAY_X = 92

# The region: the street and the ground a body on it can see.
REGION_MIN, REGION_EXTENT = [48, 40, 226], [148, 96, 306]


def load(name):
    with open(os.path.join(FESTIVAL, name)) as f:
        return json.load(f)["content"]


def save(name, stage, content):
    doc = {"campaign_id": NAME, "content": content, "dsl_version": DSL, "stage": stage}
    with open(os.path.join(CAMPAIGN, name), "w") as f:
        json.dump(doc, f, indent=2, sort_keys=True, ensure_ascii=False)
        f.write("\n")


def kept_edges():
    ids = {"node/" + p for p in PLACES}
    return [e for e in load("layout-graph.json")["edges"] if e["a"] in ids and e["b"] in ids]


def crop_terrain(plan):
    """The festival's heightfield over this slice's region, as an 8-bit grey PNG."""
    src = plan["fill"]["terrain"]
    raw = open(os.path.join(FESTIVAL, src["heightmap"]), "rb").read()
    w, h = struct.unpack(">II", raw[16:24])
    data, at = b"", 8
    while at < len(raw):
        n, kind = struct.unpack(">I4s", raw[at:at + 8])
        if kind == b"IDAT":
            data += raw[at + 8:at + 8 + n]
        at += 12 + n
    data = zlib.decompress(data)
    rows, prev = [], bytearray(w)
    for y in range(h):
        f, line = data[y * (w + 1)], bytearray(data[y * (w + 1) + 1:(y + 1) * (w + 1)])
        for x in range(w):
            a = line[x - 1] if x else 0
            b, c = prev[x], prev[x - 1] if x else 0
            if f == 1:
                p = a
            elif f == 2:
                p = b
            elif f == 3:
                p = (a + b) // 2
            elif f == 4:
                q = a + b - c
                p = min((abs(q - a), 0, a), (abs(q - b), 1, b), (abs(q - c), 2, c))[2]
            else:
                p = 0
            line[x] = (line[x] + p) & 255
        rows.append(line)
        prev = line
    x0 = REGION_MIN[0] - plan["region"]["min"][0]
    z0 = REGION_MIN[2] - plan["region"]["min"][2]
    dx, dz = REGION_EXTENT[0], REGION_EXTENT[2]
    out = b"".join(b"\0" + bytes(rows[z][x0:x0 + dx]) for z in range(z0, z0 + dz))

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))

    png = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", dx, dz, 8, 0, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(out, 9)) + chunk(b"IEND", b"")
    with open(os.path.join(CAMPAIGN, "terrain", "street.png"), "wb") as f:
        f.write(png)


def write(stations):
    """The brief, the graph, the site plan and the detail plan.

    `stations` is `{place: [(anchor, note)]}`: the marks the devices and the
    fights stand on, each authored into that place's piece.
    """
    graph, plan = load("layout-graph.json"), load("site-plan.json")
    crop_terrain(plan)
    save("geometry-brief.json", "geometry-brief", {"facts": [
        {"id": "fact/region-span", "note": "The region east to west.", "unit": "blocks",
         "value": float(REGION_EXTENT[0])},
        {"id": "fact/region-depth", "note": "The region north to south.", "unit": "blocks",
         "value": float(REGION_EXTENT[2])}]})

    nodes = []
    notes = {n["id"]: n for n in graph["nodes"]}
    for p in PLACES:
        n = notes["node/" + p]
        row = {"id": n["id"], "intent": n["intent"], "note": n["note"] + " In ruin, under the town.",
               "references": n["references"]}
        if stations.get(p):
            row["stations"] = [{"anchor": a, "kind": "point", "note": t} for a, t in stations[p]]
        nodes.append(row)
    path = ["node/" + p for p in WAY]
    save("layout-graph.json", "layout-graph", {
        "beats": [{"node": "node/quay", "objective": "obj/set-out", "quest": "quest/up-the-street"},
                  {"node": "node/street-1", "objective": "obj/climb", "quest": "quest/up-the-street"},
                  {"node": "node/street-1", "objective": "obj/last", "quest": "quest/up-the-street"},
                  {"node": "node/street-1", "objective": "obj/reach-the-top",
                   "quest": "quest/up-the-street"}],
        "critical_path": path, "edges": kept_edges(), "entry": "node/quay",
        "goal": "node/street-1", "nodes": nodes})

    alloc_min = {"node/street-1": [118, 262]}
    ids = {"node/" + p for p in PLACES}
    boxes = []
    for b in plan["boxes"]:
        if b["node"] not in ids:
            continue
        b = dict(b, atmosphere="atmosphere/drowned")
        if "way" in b:  # room over the street for the lamps' beams
            b["ceiling"] = {"open": 12}
        if b["node"] in alloc_min:
            b["min"] = alloc_min[b["node"]]
        if b["node"] == "node/quay":
            b.update(extent=[QUAY_DX, QUAY_DZ])
            b.pop("sides", None)
        boxes.append(b)
    edges = {e["id"] for e in kept_edges()}
    seams = []
    for s in plan["seams"]:
        if s["edge"] in edges:
            s = dict(s)
            if s["edge"] == "edge/flight-10-to-quay":
                s["meets"] -= QUAY_X - FESTIVAL_QUAY_X
            seams.append(s)
    mud = {"below": "minecraft:mud", "surface": "minecraft:mud",
           "when": {"patch": {"min": 430, "salt": 12, "scale": 7}}}
    save("site-plan.json", "site-plan", {
        "boxes": boxes, "seams": seams,
        "fill": {"kind": "open", "surface": "minecraft:coarse_dirt", "below": "minecraft:dirt",
                 "strata": [
                     {"below": "minecraft:tuff", "surface": "minecraft:tuff", "when": {"steep": 3}},
                     # under the town's own plots the ground is whole; the mud is outside
                     {"below": "minecraft:dirt", "surface": "minecraft:coarse_dirt",
                      "when": {"area": {"min": [88, 255], "max": [156, 459]}}},
                     mud,
                     {"below": "minecraft:dirt", "surface": "minecraft:podzol",
                      "when": {"patch": {"min": 560, "salt": 23, "scale": 9}, "y_min": 66}}],
                 "terrain": dict(plan["fill"]["terrain"], heightmap="terrain/street.png")},
        "identities": [
            {"cmp": "eq", "fact": "fact/region-span", "measure": {"axis": "x", "of": "region-extent"}},
            {"cmp": "eq", "fact": "fact/region-depth", "measure": {"axis": "z", "of": "region-extent"}}],
        "region": {"extent": REGION_EXTENT, "min": REGION_MIN}})

    details = []
    for p in PLACES:
        names = [f"anchor/node-{p}"] + [a for a, _ in stations.get(p, [])]
        bound = {a: a for a in sorted(names)}
        if p == "quay":
            bound["spawn"] = "anchor/start"
        details.append({"place": "node/" + p, "piece": f"prefab/{NAME}-{p}",
                        "anchors": bound})
    save("detail-plan.json", "detail-plan", {"details": details})
