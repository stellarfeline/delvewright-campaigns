"""Work out the town's two states and write them: `python3 make_town.py`, then `python3 make.py`.

It writes the pieces the edit batches stamp (`prefabs/hometide-dress-*`, `-ruin-*`), the tide's functions, and
`design/source/stamps.json`, which `site_plan.py` turns into batches. It reads `design/source/*.cells` (`cut.py`)."""
import glob, json, os
import dress, pieces, ruin, sets, table, tide
from cells import AIR, SOURCE, Box, split, write_pieces
from dsl import NAME, PREFABS

# The ruin comes down in districts, each a batch of its own, a few ticks apart (`town.py`): from the
# square, where the party is, outward.
DISTRICTS = {"square": lambda x, z: z < 261, "upper-street": lambda x, z: z < 327, "middle-street": lambda x, z: z < 393,
             "lower-street": lambda x, z: z < 456, "harbour": lambda x, z: True}


def split_up(cells):
    out = {n: {} for n in DISTRICTS}
    for (x, y, z), s in cells.items():
        out[next(n for n, inside in DISTRICTS.items() if inside(x, z))][(x, y, z)] = s
    return out


def hangs(box):
    """What of the day hangs or grows on something else where the ruin comes: taken away first, or the ground goes from under
    it and it drops as an item."""
    top = box.layers.pop()
    was = {c: box.get(*c) for c in top}
    box.layers.append(top)
    return {c: glow(s) for c, s in was.items() if s != top[c] and ruin.thin(s) and split(s)[0] not in (AIR, "water", "light", "cobweb")}


def glow(state):
    """What stands where a lamp hung until its own house falls: its light alone, so no room goes dark before it goes."""
    name, p = split(state)
    level = 15 if name == "lantern" else 14 if name in ("torch", "wall_torch") else 0
    if "candle" in name and "lit=true" in p:
        level = 3 * int(p.split("candles=")[1][0])
    return "light[level=%d,waterlogged=false]" % level if level else AIR


def district(box, c):
    return next(n for n, inside in DISTRICTS.items() if inside(c[0], c[2])) if box.name == "town" else box.name


def leaning(box):
    """Coral that would have nothing to hold by between two steps of the fall: what it grows on hung there in the day, or is
    another district's. It is left out."""
    gone, laid = hangs(box), box.changed()
    for (x, y, z), s in sorted(laid.items()):
        n, p = split(s)
        if not n.endswith(("_coral", "_coral_fan", "_coral_wall_fan")):
            continue
        dx, dz = ruin.SIDES[ruin.BACK[p.partition("facing=")[2].partition(",")[0]]] if n.endswith("wall_fan") else (0, 0)
        by = (x + dx, y - (not n.endswith("wall_fan")), z + dz)
        if by in gone or by in laid and district(box, by) != district(box, (x, y, z)):
            box.put(x, y, z, AIR)
            yield x, y, z


def main():
    pieces.write()  # the ruin keeps clear of every station in them
    for kind in ("dress", "ruin", "set"):
        for old in glob.glob(os.path.join(PREFABS, "%s-%s-*" % (NAME, kind))):
            os.remove(old)
    town, castle = Box("town"), Box("castle")
    town.layer()
    table.lay(town)  # its batch goes before the day's own
    town.layer(), castle.layer()
    dress.day(town, castle)
    stamps = {"dress": {"town": write_pieces("dress-town", town.changed(), "what this campaign's day adds to the town."),
                        "castle": write_pieces("dress-castle", castle.changed(), "the sail over the castle.")}, "ruin": {}}
    stamps["sets"] = {"later": write_pieces("set-later", sets.later(town), "the quay and the smithy's yard a year later."),
                      "dawn": write_pieces("set-dawn", sets.dawn(), "two boats on the open sea.")}
    ruin.night(town, castle)
    print("coral left out", [c for b in (town, castle) for c in leaning(b)])
    stamps["ruin"].update({"before-" + b.name: write_pieces("ruin-before-" + b.name, hangs(b), "what hung in the day.") for b in (town, castle)})
    parts = {**split_up(town.changed()), "castle": castle.changed()}
    for name, cells in parts.items():
        stamps["ruin"][name] = write_pieces("ruin-" + name, cells, "the town drowned, %s." % name.replace("-", " "))
        print("ruin", name, len(cells), "cells,", len(stamps["ruin"][name]), "pieces")
    print("tide", tide.write(town))
    with open(os.path.join(SOURCE, "stamps.json"), "w") as f:
        json.dump(stamps, f, indent=1, sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    main()
