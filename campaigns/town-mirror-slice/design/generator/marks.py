"""Every mark the campaign names: `{place: [(anchor, note, world cell)]}`."""
import stage
from ground import PLACES


def owner(x, y, z, alloc):
    """The place whose own cells hold this one; a street before a plot."""
    for p in PLACES:
        a = alloc["node/" + p]
        lo, ext = a["world_min"], a["extent"]
        c = [v - m for v, m in zip((x, y, z), lo)]
        if not all(0 <= v < e for v, e in zip(c, ext)):
            continue
        if any(all(v["cells"][0][i] <= c[i] <= v["cells"][1][i] for i in range(3)) for v in a.get("voids") or []):
            continue
        return p
    raise SystemExit(f"no place owns {(x, y, z)}")


def table():
    out = []

    def add(name, note, cell):
        out.append((f"anchor/{name}", note, cell))

    add("start", "where the party wakes on the quay", stage.START)
    add("fire-quay", "the quay's bonfire", stage.FIRE)
    add("choose-quay", "the board beside the fire: everything prepared, or nothing", stage.CHOOSE)
    add("fire-top", "the bonfire at the street's head", stage.TOP_FIRE)
    add("choose-top", "the board beside the top fire", stage.TOP_CHOOSE)
    for n, l in stage.LAMPS.items():
        x, z = l["at"]
        y = stage.walk(z)
        add(f"lamp-{n}", f"the ground under lamp {n}", (x, y, z))
        add(f"lamp-{n}-light", f"the light in lamp {n}", (x, y + 4, z))
        wx, wz = l["winch"]
        add(f"winch-{n}", f"the winch lamp {n}'s rope is tied to", (wx, stage.walk(wz), wz))
    rows = set()
    for n, c in stage.CASKS.items():
        x, z = c["at"]
        add(f"cask-{n}", f"cask {n}, wedged on the slope", (x, stage.walk(z), z))
        wx, wz = c["wedge"]
        add(f"wedge-{n}", f"the wedge under cask {n}", (wx, stage.walk(wz), wz))
        for _, hx, hy, hz in stage.hits(n):
            rows.add((hx, hy, hz))
    for x, y, z in sorted(rows):
        add(f"roll-{x}-{z}", "a cell the casks roll through", (x, y, z))
    for name, (x, y, z, note) in stage.FIGHTS.items():
        add(name, note, (x, y, z))
    for name, z, note in stage.LINES:
        add(name, note, (stage.X, stage.walk(z), z))
    return out


def by_place(alloc):
    out = {}
    for a, note, cell in table():
        out.setdefault(owner(*cell, alloc), []).append((a, note, cell))
    return out
