"""The tide, as functions the story calls: out in one breath, in by one breath or a layer at a time.

`tide_out` lays the bar across the harbour's mouth bare and empties what lies inside it, and the party's boat comes down
on the floor. `tide_in` puts every layer back; `tide_in_1` to `tide_in_8` are its layers from the floor up, for water
that creeps. `boat_afloat` stands the boat at her jetty again, under sail."""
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


def states(t):
    """`(out, layers, afloat)`: what each act writes, as cells."""
    water, bank = basin(t), crest(t)
    dry = {c: t.get(*c).replace("waterlogged=true", "waterlogged=false") for c in water if "waterlogged=true" in t.get(*c)}
    up, down = hull(), hull(AGROUND)
    down = {c: s for c, s in down.items() if s != AIR and (c in up or c in water or c[1] > SEA)}
    out = {**{c: AIR for c in water}, **dry, **{c: AIR for c in up}, **down, **bank}
    wet = water | {c for c in up if c[1] <= SEA}
    layers = {y: {c: "water[level=0]" for c in wet if c[1] == y and c not in down} for y in LAYERS}
    for c in dry:
        if c not in down:
            layers[c[1]][c] = t.get(*c)
    layers[SEA].update({c: "water[level=0]" if c[1] <= SEA else AIR for c in bank})
    afloat = {**{c: "water[level=0]" if c[1] <= SEA else AIR for c in down}, **hull(sail=True)}
    # what the story stands on a station of the harbour's (its lock) is the engine's: the water goes round it
    held = {cell for place in ("bay", "quay") for cell, _, _ in MARKS[place].values() if cell} & set(out) - set(up) - set(down)
    for act in (out, afloat, *layers.values()):
        for c in held:
            act.pop(c, None)
    return out, layers, afloat


def out_cells(t):
    return states(t)[0]


def write(t):
    out, layers, afloat = states(t)
    files = {"tide_out": ("The tide goes out: the bar first, then the water inside it, then the boat on the floor.", lay(
        {c: s for c, s in out.items() if s != AIR}) + lay({c: s for c, s in out.items() if s == AIR}))}
    for i, y in enumerate(LAYERS, 1):
        files["tide_in_%d" % i] = ("The water comes back, layer %d of %d from the floor." % (i, len(LAYERS)), lay(layers[y]))
    files["boat_afloat"] = ("The boat at her jetty, under sail.", lay(afloat))
    os.makedirs(FUNCTIONS, exist_ok=True)
    for name, (note, lines) in files.items():
        with open(os.path.join(FUNCTIONS, name + ".mcfunction"), "w") as f:
            f.write("# %s Written by design/generator/tide.py.\n" % note)
            f.writelines("execute positioned {{pos:%s}} run %s\n" % (MARK, l) for l in lines)
    return {n: len(l) for n, (_, l) in files.items()}
