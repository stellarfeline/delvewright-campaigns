"""The festival's street, ruined: every piece of this slice.

Each piece is read from the festival's own template, cell for cell, and turned
by rule: colour and flowers go, glass is out, lanterns are dead, plaster is off
to the mud behind it, and the house fronts have slumped. What the slice itself
needs then stands on top (the lamp beams, the winches, the wedged casks' beds,
the mud against the quay, the wreck at the street's head), and the marks the
devices and fights use are written into the piece's metadata.

Every choice is a hash of the cell, so the same program writes the same bytes.
"""
import copy, hashlib, json, os
import nbt, stage
from ground import PREFABS, NAME, PLACES, PLOTS, QUAY_X, QUAY_DX, QUAY_DZ, FESTIVAL_QUAY_X

OLD = "foot-of-the-mountain"
AIR = ("minecraft:air", None)
VOID = "minecraft:structure_void"


def h(*k):
    return int.from_bytes(hashlib.blake2b(repr(k).encode(), digest_size=6).digest(), "big") / 2 ** 48


def smooth(tag, u, v, scale):
    """Value noise in 0..1, `scale` cells to a lattice step."""
    a, b = u / scale, v / scale
    i, j = int(a // 1), int(b // 1)
    f, g = a - i, b - j
    f, g = f * f * (3 - 2 * f), g * g * (3 - 2 * g)
    p = [[h(tag, i + m, j + n) for n in (0, 1)] for m in (0, 1)]
    return (p[0][0] * (1 - f) + p[1][0] * f) * (1 - g) + (p[0][1] * (1 - f) + p[1][1] * f) * g


# where each piece's low corner stands
ORIGINS = {}


def origins():
    s = stage.STREETS
    for i, (z, y) in s.items():
        wide = 13 if i == 4 else 11
        ORIGINS[f"street-{i}"] = (stage.X - wide // 2, y - 1, z)
    return ORIGINS


def load(place):
    meta = json.load(open(os.path.join(PREFABS, f"{OLD}-{place}.json")))
    if "structure" in meta:
        root = nbt.read(os.path.join(PREFABS, meta["structure"]["file"]))
        return meta, tuple(meta["structure"]["size"]), nbt.cells(root)
    out = {}
    for t in meta["structure_set"]["parts"]:
        got = nbt.cells(nbt.read(os.path.join(PREFABS, t["file"])))
        ox, oy, oz = t["offset"]
        out.update({(x + ox, y + oy, z + oz): v for (x, y, z), v in got.items()})
    return meta, tuple(meta["structure_set"]["size"]), out


GONE = {"poppy", "dandelion", "allium", "cornflower", "oxeye_daisy", "red_tulip", "white_tulip",
        "azure_bluet", "blue_orchid", "lily_of_the_valley", "white_candle", "hay_block", "brown_carpet",
        "red_carpet", "blue_carpet", "flower_pot", "light_weighted_pressure_plate",
        "spruce_pressure_plate", "blue_wall_banner", "oak_leaves", "azalea_leaves",
        "flowering_azalea_leaves", "campfire", "wall_torch", "melon", "chest", "anvil", "lectern",
        "red_bed", "blue_bed", "dried_kelp_block", "sweet_berry_bush"}
# `mud` itself is kept to the bank under the quay: a body sinks into it, and the
# engine's walk does not cross a doorstep of it.
SWAP = {"grass_block": ("packed_mud", "coarse_dirt", "rooted_dirt", "podzol"),
        "dirt_path": ("packed_mud", "coarse_dirt"), "short_grass": ("air", "air", "dead_bush"),
        "fern": ("air", "dead_bush"), "sand": ("packed_mud", "coarse_dirt", "gravel"),
        "packed_mud": ("packed_mud", "coarse_dirt"),
        "stone_bricks": ("stone_bricks", "cracked_stone_bricks", "mossy_stone_bricks", "cracked_stone_bricks"),
        "cobblestone": ("cobblestone", "mossy_cobblestone", "cobbled_deepslate", "packed_mud"),
        "andesite": ("andesite", "mossy_cobblestone", "tuff"),
        "stone": ("tuff", "mossy_cobblestone"), "bricks": ("mud_bricks", "bricks", "granite"),
        "calcite": ("packed_mud", "tuff", "mud_bricks", "calcite"),
        "white_terracotta": ("packed_mud", "light_gray_terracotta", "mud_bricks"),
        "smooth_sandstone": ("mud_bricks", "packed_mud", "tuff"),
        "spruce_planks": ("spruce_planks", "dark_oak_planks", "spruce_planks", "air"),
        "dark_oak_planks": ("dark_oak_planks", "dark_oak_planks", "dark_oak_planks", "air"),
        "oak_planks": ("spruce_planks", "dark_oak_planks", "air"),
        "glass_pane": ("air", "air", "cobweb"), "white_stained_glass_pane": ("air", "air", "cobweb"),
        "green_stained_glass_pane": ("air",), "white_wool": ("air", "cobweb"),
        "light_gray_wool": ("air", "gray_wool"), "brown_wool": ("air",), "red_wool": ("air",),
        "blue_wool": ("air",), "yellow_wool": ("air",), "green_wool": ("air",),
        "bookshelf": ("bookshelf", "air", "dark_oak_planks")}
KEEP_SIGNS = ("_sign",)


def ruin(place, cells, org, base):
    """`cells` are piece-local; noise is taken at the world cell."""
    plot = place in PLOTS
    out = {}
    if plot:
        # The front has gone at the knees: over the ground storey, the house
        # comes down by up to two rows, more in some lengths than in others.
        def slump(x, z):
            n = smooth(place + "slump", (org[2] + z) * 1.0, 0, 4.0)
            return 2 if n > 0.62 else 1 if n > 0.42 else 0
        top = max(y for _, y, _ in cells)
        cut = base + 3
        for (x, y, z), v in cells.items():
            if y <= cut:
                out[(x, y, z)] = v
                continue
            d = slump(x, z)
            out[(x, y, z)] = cells.get((x, y + d, z), AIR) if y + d <= top else AIR
        cells = out
        out = {}
    for (x, y, z), (state, data) in cells.items():
        name, _, props = state.removeprefix("minecraft:").partition("[")
        wx, wy, wz = org[0] + x, org[1] + y, org[2] + z
        r = h("cell", wx, wy, wz)
        ground = y < base
        if name in ("air", "structure_void"):
            out[(x, y, z)] = (state, data)
            continue
        if name in GONE or name.startswith("potted_"):
            out[(x, y, z)] = AIR
        elif name == "lantern":
            hung = "hanging=true" in props
            out[(x, y, z)] = (("minecraft:iron_chain[axis=y,waterlogged=false]" if hung else
                               "minecraft:black_candle[candles=1,lit=false,waterlogged=false]"), None)
        elif name.endswith("_door"):
            out[(x, y, z)] = AIR
        elif name == "mud":
            out[(x, y, z)] = (state if place == "quay" else "minecraft:packed_mud", None)
        elif name in SWAP:
            pick = SWAP[name]
            if ground and name == "cobblestone":
                pick = ("cobblestone", "cobblestone", "mossy_cobblestone", "cobbled_deepslate")
                if smooth("silt", wx, wz, 3.0) > 0.72:
                    pick = ("packed_mud",)
            new = pick[int(r * len(pick))]
            if ground and new == "air":
                new = pick[0]
            out[(x, y, z)] = ("minecraft:" + new if new != "podzol" else "minecraft:podzol[snowy=false]", None)
        elif plot and y > base + 3 and (
                "stairs" in name or "slab" in name) and smooth(place + "roof", wx, wz, 2.6) > 0.6:
            out[(x, y, z)] = AIR
        elif plot and y > base + 3 and ("log" in name or "wood" in name) and r > 0.9:
            out[(x, y, z)] = AIR
        else:
            out[(x, y, z)] = (state, data)
    # A front on the plot's edge stands on its own wall: a hole in it is boarded
    # over, unless everything over the hole has gone too.
    if plot:
        ex = {min(x for x, _, _ in out) + 1, max(x for x, _, _ in out) - 1}
        ez = {min(z for _, _, z in out) + 1, max(z for _, _, z in out) - 1}
        rows = max(y for _, y, _ in out)
        for x, z in {(x, z) for x, _, z in out if x in ex or z in ez}:
            over = False
            for y in range(rows, base - 1, -1):
                now, was = out.get((x, y, z), AIR)[0], cells.get((x, y, z), AIR)[0]
                if over and "lantern" in was:
                    out[(x, y, z)] = ("minecraft:dark_oak_planks", None)
                elif now != "minecraft:air":
                    over = over or now != VOID
                elif over and was not in ("minecraft:air", VOID) and not any(
                        k in was for k in ("carpet", "sign", "flower", "tulip", "grass", "lantern", "_door")):
                    out[(x, y, z)] = ("minecraft:dark_oak_fence" if "pane" in was else "minecraft:dark_oak_planks", None)
    # nothing is left hanging on nothing: small plants and candles need a floor
    for (x, y, z), (state, _) in list(out.items()):
        if any(k in state for k in ("dead_bush", "candle", "_trapdoor", "iron_chain", "_sign", "ladder")):
            under = out.get((x, y - 1, z), AIR)[0]
            over = out.get((x, y + 1, z), AIR)[0]
            hang = "iron_chain" in state or "hanging_sign" in state
            if (over if hang else under).startswith("minecraft:air") and "ladder" not in state:
                out[(x, y, z)] = AIR
            elif "dead_bush" in state and not any(
                    k in under for k in ("dirt", "podzol", "terracotta")):
                out[(x, y, z)] = AIR
    return out


class World:
    """The slice's own building work, in world cells, over every piece at once."""

    def __init__(self):
        self.at = {}

    def put(self, x, y, z, block):
        self.at[(x, y, z)] = ("minecraft:" + block, None)

    def fill(self, x0, y0, z0, x1, y1, z1, block):
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    self.put(x, y, z, block)


POST = "stripped_dark_oak_log[axis=y]"


def works():
    w = World()
    # The street lamps: a post either side, a beam across seven up, and a guy
    # line down to the winch on its own short post.
    for n, l in stage.LAMPS.items():
        (x, z), (wx, wz) = l["at"], l["winch"]
        y = stage.walk(z)
        if n >= 3:
            for px in (118, 126):
                w.fill(px, y, z, px, y + 7, z, POST)
            w.fill(118, y + 8, z, 126, y + 8, z, "stripped_dark_oak_log[axis=x]")
        elif n == 1:
            w.fill(x, y, 462, x, y + 7, 462, POST)
            w.fill(x, y + 8, 462, x, y + 8, z, "stripped_dark_oak_log[axis=z]")
            w.put(x, y + 7, 463, "dark_oak_fence")
        else:
            w.fill(115, y, z, 115, y + 7, z, POST)
            w.fill(115, y + 8, z, x, y + 8, z, "stripped_dark_oak_log[axis=x]")
            w.put(116, y + 7, z, "dark_oak_fence")
        wy = stage.walk(wz)
        if n >= 3:
            w.fill(118, wy, wz, 118, wy + 2, wz, "dark_oak_fence")
        w.fill(wx, wy, wz, wx, wy + 1, wz, "air")
    # The casks' beds: the kerb is cleared for them.
    for c in stage.CASKS.values():
        (x, z), y = c["at"], stage.walk(c["at"][1])
        w.fill(x - 1, y, z - 1, x + 1, y + 3, z + 2, "air")
    # their way down is swept
    for z in range(268, 309):
        w.fill(120, stage.walk(z), z, 124, stage.walk(z) + 2, z, "air")
    for z in range(335, 376):
        w.fill(120, stage.walk(z), z, 124, stage.walk(z) + 2, z, "air")
    # The upper windows the throwers stand at: a sill, a floor behind it, and a
    # stair of rubble up to it from the yard so that a player can reach them.
    for side, x, y, z in ((1, 114, 74, 400), (-1, 131, 74, 400), (-1, 130, 82, 312), (1, 114, 84, 290)):
        for dz in range(-2, 3):
            for dx in range(0, 3):
                w.put(x - side * dx, y - 1, z + dz, "dark_oak_planks")
                w.fill(x - side * dx, y, z + dz, x - side * dx, y + 1, z + dz, "air")
            face = x + side
            w.fill(face, y - 4, z + dz, face, y - 1, z + dz, "spruce_planks" if dz % 2 else POST)
            w.fill(face, y, z + dz, face, y + 1, z + dz, "air")
            if dz in (-2, 2):
                w.fill(face, y, z + dz, face, y + 2, z + dz, POST)
            w.put(face, y + 2, z + dz, "stripped_dark_oak_log[axis=z]")
        for i in range(4):  # rubble steps, against the wall beside the window
            yy = y - 1 - i
            w.fill(x, y - 4, z + 3 + i, x + side, yy, z + 3 + i, "mossy_cobblestone")
            w.fill(x, yy + 1, z + 3 + i, x + side, yy + 3, z + 3 + i, "air")
        w.fill(x, y, z + 2, x, y + 1, z + 2, "air")
        w.fill(x + side, y, z + 2, x + side, y + 1, z + 2, "air")
    # The weaver's front has come down over the window: nothing hides the thrower.
    w.fill(128, 82, 310, 128, 96, 314, "air")
    # What the eaves' lot lie on: the smithy's gutter board, and across from it
    # the frame of a stall that fell against the pen.
    w.fill(115, 79, 353, 116, 79, 356, "dark_oak_planks")
    w.fill(115, 80, 353, 116, 82, 356, "air")
    w.fill(127, 79, 351, 127, 79, 356, "dark_oak_planks")
    for z in (351, 356):
        w.fill(127, 74, z, 127, 78, z, POST)
    # The quay's mud: pits a body can stand in to the waist.
    for x, z in ((131, 473), (135, 473), (118, 474), (122, 474), (116, 476), (124, 476), (133, 476), (128, 475)):
        w.put(x, 63, z, "air")
    # The street's head is shut: a cart and the fallen front of the square.
    for x in range(118, 127):
        top = 82 + 2 + int(3 * h("wreck", x))
        for y in range(82, top + 1):
            w.put(x, y, 262, ("dark_oak_planks", "mossy_cobblestone", "spruce_planks", "mud_bricks")[
                int(4 * h("wreck", x, y))])
    return w.at


def quay(cells, size):
    """The festival's quay, its middle 46 columns, and the mud against it."""
    dx = QUAY_DX + 2
    shift = QUAY_X - FESTIVAL_QUAY_X
    out = {}
    for x in range(dx):
        for y in range(size[1]):
            for z in range(QUAY_DZ + 2):
                if z <= 10:
                    sx = min(max(x + shift, 1), size[0] - 2)
                    out[(x, y, z)] = cells.get((sx, y, z), AIR)
                elif y == 0:
                    wx, wz = QUAY_X - 1 + x, 459 + z
                    soft = smooth("mudbank", wx, wz, 4.0)
                    out[(x, y, z)] = ("minecraft:" + ("mud" if soft < 0.7 else "packed_mud"), None)
                else:
                    out[(x, y, z)] = AIR
    return out


def boxes(cells):
    """Maximal runs of `cells`, merged x then z then y."""
    left, out = set(cells), []
    for c in sorted(cells):
        if c not in left:
            continue
        x, y, z = c
        z1 = z
        while (x, y, z1 + 1) in left:
            z1 += 1
        x1 = x
        while all((x1 + 1, y, k) in left for k in range(z, z1 + 1)):
            x1 += 1
        y1 = y
        while all((i, y1 + 1, k) in left for i in range(x, x1 + 1) for k in range(z, z1 + 1)):
            y1 += 1
        for i in range(x, x1 + 1):
            for j in range(y, y1 + 1):
                for k in range(z, z1 + 1):
                    left.discard((i, j, k))
        out.append({"from": [x, y, z], "to": [x1, y1, z1]})
    return out


def contract(cells, base, seams):
    """One open room: every cell a body can be in, from the floor course up, and
    the ways out the plan cut."""
    free = {c for c, (s, _) in cells.items() if c[1] >= base and s == "minecraft:air"}
    edges, faces = [], []
    for s in seams:
        lo, hi = s["cells"]
        way = [c for c in free if all(a <= q <= b for a, q, b in zip(lo, c, hi))]
        edges.append({"a": "room", "b": "exterior", "class": "walk", "rise": 0,
                      "via": {"region": s["edge"].split("/")[1] + "-way", "boxes": boxes(way)}})
        faces.append({"space": "room", "class": "walk", "dir": s["face"],
                      "opening": {"from": lo, "to": hi}})
    return {"entry": "room", "spaces": {"room": {"envelope": "open", "boxes": boxes(free)}},
            "edges": edges, "faces": faces}


def build(marks, alloc):
    """Write every piece. `marks` is `{place: {anchor: world cell}}`."""
    work, used = works(), set()
    for place in PLACES:
        meta, size, cells = load(place)
        org = tuple(alloc["node/" + place]["world_min"])
        if place == "quay":
            cells = quay(cells, size)
        size = tuple(alloc["node/" + place]["extent"])
        base = alloc["node/" + place]["datum_y"]
        # a frame that reaches down a bank stands on more courses than the festival's
        cells = {(x, y + base - 1, z): v for (x, y, z), v in cells.items()}
        for x in range(size[0]):
            for y in range(base - 1):
                for z in range(size[2]):
                    cells[(x, y, z)] = ("minecraft:mud", None)
        for x in range(size[0]):
            for y in range(size[1]):
                for z in range(size[2]):
                    cells.setdefault((x, y, z), AIR)
        # What a festival neighbour owned and this slice leaves out is ground here.
        for c, (block, _) in list(cells.items()):
            if block == VOID:
                cells[c] = AIR if c[1] >= base else ("minecraft:coarse_dirt", None)
        cells = ruin(place, cells, org, base)
        for (x, y, z), v in work.items():
            c = (x - org[0], y - org[1], z - org[2])
            if c in cells and cells[c][0] != VOID and all(0 <= a < b for a, b in zip(c, size)):
                cells[c] = v
                used.add((x, y, z))
        for v in alloc["node/" + place].get("voids") or []:  # cells another place owns
            lo, hi = v["cells"]
            for c in [c for c in cells if all(a <= q <= b for a, q, b in zip(lo, c, hi))]:
                cells[c] = (VOID, None)
        stem = f"{NAME}-{place}"
        version = (meta.get("structure") or meta.get("structure_set"))["data_version"]
        nbt.write(os.path.join(PREFABS, stem + ".nbt"), nbt.template(size, cells, version))
        anchors = {}
        for a, (x, y, z) in marks.get(place, {}).items():
            c = [x - org[0], y - org[1], z - org[2]]
            if not all(0 <= v < s for v, s in zip(c, size)):
                raise SystemExit(f"{a} at {(x, y, z)} is outside {place}: {c} of {size}")
            anchors[a] = {"pos": c, "facing": "south", "resolves_to": "space:room"}
        doc = {"prefab_id": f"prefab/{stem}",
               "structure": {"file": stem + ".nbt", "id": stem, "size": list(size),
                             "data_version": version,
                             "generator": f"campaigns/{NAME}/design/generator/pieces.py"},
               "anchors": anchors, "spatial_contract": contract(cells, base, alloc["node/" + place]["seams"]), "connectors": [], "walk_y": base,
               "shown_faces": meta["shown_faces"],
               "lighting": {"profile": "dark", "measured_min_light": 0, "measured": "",
                            "method": "a night street: its light is the lamps the campaign hangs"},
               "license": {"source": "original", "spdx": "GPL-3.0-or-later",
                           "note": f"Original Delvewright project asset: the festival piece prefab/{OLD}-{place} "
                                   "of this library, ruined by rule. No third-party material.",
                           "provenance": f"Written by campaigns/{NAME}/design/generator/pieces.py from "
                                         f"{OLD}-{place}; every choice is a hash of the cell."}}
        with open(os.path.join(PREFABS, stem + ".json"), "w") as f:
            json.dump(doc, f, indent=2, sort_keys=True)
            f.write("\n")
    lost = {k: v for k, v in work.items() if k not in used and v[0] != "minecraft:air"}
    if lost:
        print("building work outside every piece:", len(lost), sorted(lost)[:8])
