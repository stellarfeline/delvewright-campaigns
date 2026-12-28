"""The tide, as functions the story calls.

`tide_out` empties the harbour inside its bar and `boat_aground` lays the bar bare and the party's boat on
the floor. `tide_in_1` to `tide_in_8` put the water back a layer at a time from the floor up; `boat_afloat` stands the boat
at her jetty again, under sail. `town.py` and `guest.py` call them, each in the moment the story moves the water."""
import os
from cells import AIR, split
from dress import AGROUND, SEA, bar, floor, hull, silt
from dsl import CAMPAIGN
from marks import MARKS

FUNCTIONS = os.path.join(CAMPAIGN, "content", "function")
MARK, AT = "anchor/quay-board", (113, 64, 460)
LAYERS = range(55, SEA + 1)


def crest(t):
    """The bar's cells above the day's water line: `{cell: state}`."""
    out = {}
    for x, z, top in bar():
        for y in range(SEA, top + 1):
            if split(t.get(x, y, z))[0] in (AIR, "water") and floor(t, x, z) < y:
                out[(x, y, z)] = silt(x, z)
    return out


def basin(t):
    """Every cell of water the bar shuts in, by layer. Refused if it reaches the open sea."""
    shut, seen, todo = crest(t), set(), [(125, 58, 485)]
    while todo:
        c = todo.pop()
        s = t.get(*c)
        if c in seen or c in shut or c[1] > SEA or not (
                "waterlogged=true" in s or split(s)[0] in ("water", "kelp", "kelp_plant", "seagrass", "tall_seagrass")):
            continue
        seen.add(c)
        x, y, z = c
        assert z < 512 and 80 < x < 152, "the tide's basin is open to the sea at %s" % (c,)
        todo += [(x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, z + 1), (x, y, z - 1)]
    return seen


def rows(cells):
    """Runs along x: `(x0, x1, y, z)`."""
    out = []
    for x, y, z in sorted(cells, key=lambda c: (c[1], c[2], c[0])):
        if out and out[-1][1:] == (x - 1, y, z):
            out[-1] = (out[-1][0], x, y, z)
        else:
            out.append((x, x, y, z))
    return out


def rel(x, y, z):
    return " ".join("~%s" % (d or "") for d in (x - AT[0], y - AT[1], z - AT[2]))


def lay(cells):
    """Lines that lay `{cell: state}`, a run at a time."""
    by, out = {}, []
    for c, s in cells.items():
        by.setdefault(s, set()).add(c)
    for s in sorted(by):
        for x0, x1, y, z in rows(by[s]):
            out.append("fill %s %s minecraft:%s" % (rel(x0, y, z), rel(x1, y, z), s) if x1 > x0 else "setblock %s minecraft:%s" % (rel(x0, y, z), s))
    return out


def boxes(cells):
    """Boxes one layer high that hold exactly `cells`: `[(low corner, high corner)]`."""
    out, open_ = [], {}
    for x0, x1, y, z in rows(cells):
        k = open_.get((x0, x1, y))
        if k is not None and out[k][1][2] == z - 1:
            out[k] = (out[k][0], (x1, y, z))
        else:
            open_[(x0, x1, y)] = len(out)
            out.append(((x0, y, z), (x1, y, z)))
    return out


HELD = {MARKS["bay"]["lock"][0]}  # a block the story stands on its station: the engine's, and the water goes round it


def states(t):
    """What each act writes, as cells: `(empty, aground, wet, afloat)`."""
    water, bank = basin(t), crest(t)
    boat = hull()  # she comes down with the tide, whatever stands in her sides
    wet, drunk = {c: t.get(*c) for c in water if "waterlogged=true" in t.get(*c) and c not in boat}, {}
    # whatever can hold water has drunk it by now, standing in the sea: all of it is laid again dry
    (x0, z0), (x1, z1) = [[f(c[i] for c in water) for i in (0, 2)] for f in (min, max)]
    for x in range(x0 - 1, x1 + 2):
        for y in LAYERS:
            for z in range(z0 - 1, z1 + 2):
                if "waterlogged=false" in t.get(x, y, z):
                    drunk[(x, y, z)] = t.get(x, y, z)
    dry = {c: s.replace("waterlogged=true", "waterlogged=false") for c, s in wet.items()}
    up, down = boat, hull(AGROUND)
    down = {c: s for c, s in down.items() if s != AIR and (c in up or c in water or c[1] > SEA)}
    empty = {c: AIR for c in {**dict.fromkeys(water), **up} if c not in dry and c not in down}
    afloat = {**{c: "water[level=0]" if c[1] <= SEA else AIR for c in {**down, **bank}}, **hull(sail=True)}
    acts = [{c: s for c, s in act.items() if c not in HELD} for act in (empty, {**drunk, **dry, **down, **bank}, wet, afloat)]
    return *acts,


def out_cells(t):
    empty, aground, *_ = states(t)
    return {**empty, **aground}


def write(t):
    empty, aground, wet, afloat = states(t)
    files = {"tide_out": ("The tide goes out of the harbour.", lay(empty)),
             "boat_aground": ("What the tide leaves: the bar bare across the mouth, and the boat on the floor.", lay(aground)),
             "boat_afloat": ("The bar under again, and the boat at her jetty, under sail.", lay(afloat))}
    # the water is laid over just the cells the tide emptied, with no filter: a filtered fill is water that may not be there
    for i, y in enumerate(LAYERS, 1):
        files["tide_in_%d" % i] = ("The water comes back, layer %d of %d from the floor." % (i, len(LAYERS)), [
            "fill %s %s minecraft:water" % (rel(*a), rel(*b)) for a, b in boxes(c for c in empty if c[1] == y)]
            + lay({c: s for c, s in wet.items() if c[1] == y}))
    os.makedirs(FUNCTIONS, exist_ok=True)
    for name, (note, lines) in files.items():
        with open(os.path.join(FUNCTIONS, name + ".mcfunction"), "w") as f:
            f.write("# %s Written by design/generator/tide.py.\n" % note)
            f.writelines("execute positioned {{pos:%s}} run %s\n" % (MARK, l) for l in lines)
    return {n: len(l) for n, (_, l) in files.items()}
