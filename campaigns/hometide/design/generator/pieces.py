"""The festival's pieces, under this campaign's name where its story needs stations of its own: the same blocks, the same
template files, and the stations of `marks.py` written into the piece's metadata."""
import json, os
import nbt
from dsl import PREFABS
from marks import MARKS, MEANWHILE

OLD, NEW = "foot-of-the-mountain", "hometide"
# The world cell of each piece's low corner: `delvec allocation campaigns/hometide --all`, `world_min`.
ORIGIN = {"square": (107, 83, 229), "cathedral": (138, 83, 215), "quay": (91, 63, 459), "bay": (104, 54, 470),
          "castle": (169, 160, 41), "road-23": (120, 123, 128), "pond": (170, 72, 360), "shoals": (71, 54, 501),
          "street-1": (117, 81, 261), "street-4": (116, 75, 327), "street-5": (117, 73, 349), "street-6": (117, 71, 371),
          "street-7": (117, 69, 393), "street-8": (117, 67, 415), "street-2": (117, 79, 283),
          "bakery": (94, 81, 262), "chandler": (96, 71, 373), "lighthouse": (186, 67, 468),
          "street-3": (117, 77, 305), "street-9": (117, 65, 437), "flight-2": (118, 79, 276), "flight-3": (118, 77, 298),
          "flight-5": (118, 73, 342), "flight-6": (118, 71, 364), "flight-7": (118, 69, 386),
          "cooper": (127, 71, 373), "netloft": (96, 67, 417), "smithy": (92, 73, 350), "weaver": (127, 77, 306),
          "apothecary": (127, 81, 262), "merchant": (127, 79, 284), "terrace-cottage": (75, 69, 382)}
# The festival's hidden ways down: the piece each opened in, and the cells of its hatch. Here they are floor.
HATCHES = {"castle": ("castle-vault", (24, 3, 74), (26, 3, 76)), "apothecary": ("apothecary-to-den-shaft", (6, 1, 9), (6, 1, 9)),
           "merchant": ("merchant-to-free-traders-cellar", (8, 1, 5), (8, 1, 5)),
           "terrace-cottage": ("terrace-cottage-to-nisse-hall", (4, 1, 3), (4, 1, 3))}

# What stands loose on a block this campaign takes away: the load writes a clearing from the bottom up, and a lantern whose
# table goes first falls to the ground as an item. These are left out of the piece. `(low corner, high corner)`, in the world.
LOOSE = {"square": ((109, 85, 231), (135, 95, 252)), "merchant": ((145, 80, 287), (146, 80, 294)),
         "cathedral": ((155, 105, 240), (155, 105, 240))}


def template(place, doc):
    """The piece's own template, or templates where it is laid in parts, without the lanterns and carpets of its `LOOSE` box."""
    old, new, (lo, hi) = "%s-%s" % (OLD, place), "%s-%s" % (NEW, place), LOOSE[place]
    whole = doc.get("structure_set")
    if whole:
        whole["base"] = new
    for part in whole["parts"] if whole else [doc["structure"]]:
        t = nbt.read(os.path.join(PREFABS, part["file"]))
        palette = t["palette"][1][1]
        names = [p["Name"][1] for p in palette]
        if "minecraft:air" not in names:
            names.append("minecraft:air")
            palette.append({"Name": (nbt.STR, "minecraft:air")})
        for b in t["blocks"][1][1]:
            cell = [p + d + o for p, d, o in zip(b["pos"][1][1], part.get("offset", (0, 0, 0)), ORIGIN[place])]
            if names[b["state"][1]].endswith(("lantern", "carpet")) and all(a <= c <= z for a, c, z in zip(lo, cell, hi)):
                b["state"] = (nbt.INT, names.index("minecraft:air"))
        part.update(file=part["file"].replace(old, new), id=part["id"].replace(old, new))
        nbt.write(os.path.join(PREFABS, part["file"]), t)


def inside(cell, boxes):
    return any(all(a <= c <= b for a, c, b in zip(x["from"], cell, x["to"])) for x in boxes)


def holds(contract, cell):
    """The space, or the region nobody walks, that holds this cell of a piece."""
    for kind, regions in (("space", contract["spaces"]), ("no_body", contract.get("no_body", {}))):
        for name, r in regions.items():
            if inside(cell, r["boxes"]):
                return "%s:%s" % (kind, name)
    return None


def write():
    """Answers `{place: [(station, note)]}` for the graph."""
    out = {}
    for place in ORIGIN:
        stations = MARKS.get(place, {})
        out[place] = []
        with open(os.path.join(PREFABS, "%s-%s.json" % (OLD, place))) as f:
            doc = json.load(f)
        doc["prefab_id"] = "prefab/%s-%s" % (NEW, place)
        if place in LOOSE:
            template(place, doc)
        own = {}
        if place in HATCHES:
            seam = "seam-" + HATCHES[place][0]
            c = doc["spatial_contract"]
            c["edges"] = [e for e in c["edges"] if e.get("bar", {}).get("region") != seam]
            c["faces"] = [f for f in c["faces"] if not (f["class"] == "barred" and f["dir"] == "down")]
            del doc["anchors"]["anchor/" + seam]
        if place == "cathedral":  # the festival's bell tower was shut; here a door and a stair make it a room (dress.py)
            c = doc["spatial_contract"]
            c["spaces"]["part-tower"] = {"boxes": c["no_body"].pop("part-tower")["boxes"], "envelope": "sealed", "part": "part/tower"}
            c["edges"].append({"a": "part-church", "b": "part-tower", "class": "walk", "rise": 0})
        for name, (cell, facing, note) in stations.items():
            if name != "spawn":  # the engine's own name, which no story file uses
                out[place].append(("anchor/" + name, note))
            if cell is None:  # the festival's own station
                continue
            cell = MEANWHILE.get(name, cell)
            pos = [c - o for c, o in zip(cell, ORIGIN[place])]
            own["anchor/" + name] = {"pos": pos, "facing": facing}
            where = holds(doc["spatial_contract"], pos)
            if where:
                own["anchor/" + name]["resolves_to"] = where
        # an actor's or a body's own marks stay; the festival's devices do not
        doc["anchors"] = {**{k: v for k, v in doc["anchors"].items()
                             if k.startswith(("anchor/node-", "anchor/seam-", "anchor/unlock-"))
                             or k in ("anchor/arrival", "anchor/lamp-room", "anchor/bakery-counter") or k[7:] in stations or not stations}, **own}
        with open(os.path.join(PREFABS, "%s-%s.json" % (NEW, place)), "w") as f:
            json.dump(doc, f, indent=2, sort_keys=True)
            f.write("\n")
    return out
