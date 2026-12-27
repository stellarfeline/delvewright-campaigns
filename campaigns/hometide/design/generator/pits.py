"""No hole in the ruin keeps who falls into it: every pocket the night leaves that a body can fall into and not jump out of
gets a step, a block at a time, until it can."""
import ruin
from cells import split

JUMP, STEP, LARGE = 1.25, 0.6, 6  # the rise a jump clears, and a walk; a pocket of more cells than this has room to be judged by the proof alone
CLIMBS = {"ladder", "vine", "scaffolding", "cave_vines", "cave_vines_plant"}
LIDS = {"lantern", "soul_lantern", "iron_chain"}  # what hangs over a head and stops it: no jump under one
SIDES = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1))
EARTH = {"mud", "packed_mud", "dirt", "coarse_dirt", "rooted_dirt", "grass_block", "muddy_mangrove_roots", "clay"}


def top(state):
    """How high a body stands on what is in a cell, from the cell's floor: 0 where it stands in the cell."""
    n, p = split(state)
    if ruin.thin(state) or n == "water" or n.endswith("_door") or "trapdoor" in n and "open=true" in p:
        return 0
    if n.endswith("slab"):
        return 0.5 if "type=bottom" in p else 1
    if n.endswith("stairs"):
        return 0.5 if "half=bottom" in p else 1
    if "trapdoor" in n:
        return 0.1875 if "half=bottom" in p else 1
    return 1.5 if "fence" in n or n.endswith("_wall") else 1


class Pits:
    def __init__(self, box):
        self.b, self.seen = box, {}

    def top(self, x, y, z):
        return top(self.b.get(x, y, z)) if self.b.holds(x, y, z) else 1

    def lid(self, x, y, z):
        """Nobody jumps with this over their head."""
        return self.top(x, y, z) > 0 or self.b.holds(x, y, z) and split(self.b.get(x, y, z))[0] in LIDS

    def feet(self, x, y, z):
        """The height a body stands at in this cell, or None."""
        k = (x, y, z)
        if k not in self.seen:
            h, self.seen[k] = self.top(*k), None
            if self.top(x, y + 1, z) == 0:
                if 0 < h < 1 and self.top(x, y + 2, z) == 0:
                    self.seen[k] = y + h
                elif h == 0 and self.top(x, y - 1, z) >= 1:
                    self.seen[k] = y + self.top(x, y - 1, z) - 1
        return self.seen[k]

    def steps(self, p):
        """Where one step, jump or fall leads; None for a fall out of sight."""
        (x, y, z), f = p, self.feet(*p)
        for a, c in SIDES:
            u, v = x + a, z + c
            if a and c and (self.top(u, y + 1, z) or self.top(x, y + 1, v)):
                continue
            g = self.feet(u, y + 1, v)
            if g is not None and g - f <= (STEP if self.lid(x, y + 2, z) else JUMP):
                yield u, y + 1, v
                continue
            if self.top(u, y + 1, v):
                continue
            for q in range(y, y - 60, -1):
                g = self.feet(u, q, v)
                if g is not None and g - f <= JUMP:
                    yield u, q, v
                if g is not None or self.top(u, q, v):
                    break
            else:
                yield None

    def pocket(self, p):
        """The cells a body is kept in from here, or None where it gets away."""
        mine, todo = {p}, [p]
        while todo:
            q = todo.pop()
            if any(split(self.b.get(*c))[0] in CLIMBS for c in (q, (q[0], q[1] + 1, q[2]))):
                return None
            for n in self.steps(q):
                if n is None:
                    return None
                if n not in mine:
                    mine.add(n)
                    todo.append(n)
            if len(mine) > LARGE:
                return None
        return mine

    def mouth(self, mine):
        """A cell of the pocket under open air up to a rim a body stands on, or None."""
        for x, y, z in sorted(mine):
            for a, c in SIDES[:4]:
                for h in range(y, y + 14):
                    if self.top(x, h, z) == 1 or self.top(x, h + 1, z):
                        break
                    if h > y and self.feet(x + a, h, z + c) is not None and (x + a, h, z + c) not in mine:
                        return x, y, z
        return None

    def all(self, cells):
        near = {(x + a, y + d, z + c) for x, y, z in cells for a in (-1, 0, 1) for d in (-1, 0, 1, 2) for c in (-1, 0, 1)}
        out = {}
        for p in sorted(near):
            if self.b.holds(*p) and self.feet(*p) is not None:
                mine = self.pocket(p)
                at = mine and self.mouth(mine)
                if at:
                    out[at] = mine
        return out


def fill(box, keep):
    """Over the box's top layer, the night's own. A pocket the day has too is the place's, not the ruin's."""
    night = box.layers.pop()
    by_day = set().union(*Pits(box).all(night).values(), set())
    box.layers.append(night)
    laid, cells = [], set(night)
    while True:
        found = {at: mine for at, mine in Pits(box).all(cells).items() if not mine & by_day and at not in keep}
        found = {at: mine for at, mine in found.items() if split(box.get(*at))[0] not in ("lantern", "soul_lantern")}
        if not found:
            return laid
        for at in found:
            x, y, z = at
            sides = [split(box.get(x + a, y, z + c)) for a, c in SIDES[:4]]
            if split(box.get(*at))[0] in ("water", "sea_pickle"):
                block = "mud" if any(n in EARTH for n, _ in sides) else "mossy_stone_bricks"
            else:
                whole = [n for n, p in sides if n.endswith(("planks", "bricks", "cobblestone", "tiles", "tuff")) or n in EARTH]
                block = max(sorted(set(whole)), key=whole.count) if whole else "packed_mud"
            box.put(x, y, z, block)
            laid.append((at, block))
        cells = {at for at in found}
