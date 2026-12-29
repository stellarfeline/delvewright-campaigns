"""The town by night: the people of the afternoon, still in their festival clothes, as the sea has them now.

Painted over the day's own skins (this project's own), at twice their grain: wet skin, wide fish eyes that catch the light,
the festive smile grown too wide and with too many small teeth, gills, barnacles, and weed through the good clothes.
A face is a head they wear (`face`); a jacket is an armour picture nobody else in the town wears (`coat`), so a group is not
a row of copies. No picture of the game's is read or copied; only the layout of its sheets is the game's."""
import math, os
import faces
from cells import h, smooth
from dsl import CAMPAIGN, NAME

N = 2  # grains to a pixel of the day's skins
HEAD, HAT, BODY, ARM, LEG = (0, 0, 8, 8, 8), (32, 0, 8, 8, 8), (16, 16, 8, 12, 4), (40, 16, 4, 12, 4), (0, 16, 4, 12, 4)
WEED, SHELL, LIT = [(34, 54, 34), (48, 70, 38), (70, 84, 44)], [(186, 182, 164), (136, 130, 118), (56, 52, 52)], (255, 252, 206)
# who has a face by night: (whose, seed, the hair turned by this, or None)
GUESTS = {"hanne": ("elin", 1, None), "torvald": ("torvald", 2, None), "brann": ("vidar", 3, None), "sigurd": ("oskar", 4, None), "tove": ("sanna", 5, None),
          "magnhild": ("magnhild", 6, None), "bernt": ("bernt", 7, None), "inga": ("inga", 8, None), "maren": ("hedda", 12, None),
          "a-cousin": ("magnhild", 9, (0.55, 0.42, 0.34)), "a-brother": ("bernt", 10, (1.25, 0.8, 0.5)), "a-neighbour": ("inga", 11, (0.5, 0.5, 0.55))}


def sides(box, n=N):
    """Every grain of a box on its sheet: (sheet x, sheet y, side, across, down, width, height, a place round the box)."""
    u, v, w, hh, d = (k * n for k in box)
    for side, x0, y0, a, b, turn in (("right", u, v + d, d, hh, 0), ("front", u + d, v + d, w, hh, d), ("left", u + d + w, v + d, d, hh, d + w),
                                     ("back", u + 2 * d + w, v + d, w, hh, 2 * d + w), ("top", u + d, v, w, d, 0), ("under", u + d + w, v, w, d, 0)):
        for j in range(b):
            for i in range(a):
                yield x0 + i, y0 + j, side, i, j, a, b, turn + i


def mix(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))


def grey(c):
    return 0.3 * c[0] + 0.55 * c[1] + 0.15 * c[2]


class Sheet:
    def __init__(self, w, hh):
        self.w, self.h, self.px = w, hh, {}

    def put(self, x, y, c, a=255):
        self.px[x, y] = tuple(max(0, min(255, int(v))) for v in c[:3]) + (a,)

    def rows(self):
        return [bytearray(b"".join(bytes(self.px.get((x, y), (0, 0, 0, 0))) for x in range(self.w))) for y in range(self.h)]

    def save(self, folder, name):
        os.makedirs(os.path.join(CAMPAIGN, folder), exist_ok=True)
        faces.write_png(os.path.join(CAMPAIGN, folder, name + ".png"), self.w, self.h, self.rows())


def day(who):
    w, hh, rows = faces.read(os.path.join(faces.FROM, who + ".png"))
    return lambda x, y: tuple(rows[y // N][x // N * 4:x // N * 4 + 4])


def wet_skin(c, seed, x, y):
    """Fish-belly pale, blotched green and violet, a drop of light here and there."""
    k = grey(c) / 175
    s = mix((158, 182, 168), (118, 150, 146), smooth(seed + 20, x, y, 5.0))
    s = mix(s, (128, 116, 146), 0.35 * max(0, smooth(seed + 21, x, y, 3.0) - 0.45))
    s = tuple(v * (0.72 + 0.3 * k) * (0.95 + 0.1 * h(seed, x, y)) for v in s)
    return mix(s, (226, 240, 232), 0.6) if h(seed + 1, x, y) > 0.965 else s


def soaked(c, seed, x, y, turned=None):
    """Hair or cloth full of water: darker, a little green, running downward."""
    if turned:
        g = grey(c)
        c = tuple(min(255, g * t * 1.15) for t in turned)
    k = 0.52 + 0.22 * smooth(seed + 30, x, y / 5, 1.6)
    c = tuple(v * k for v in c)
    return mix(c, (30, 58, 50), 0.2)


def shell(s, x, y, seed=0):
    """Barnacles, two or three grown together: a pale rim, a dark mouth."""
    for k, (p, q) in enumerate(((0, 0), (2, 1), (-1, 2))[:2 + (h(seed, x, y) > 0.5)]):
        for i, j, c in ((0, 0, 0), (1, 0, 1), (0, 1, 1), (1, 1, 2)) if k != 1 else ((0, 0, 1), (0, 1, 2)):
            if (x + p + i, y + q + j) in s.px:
                s.put(x + p + i, y + q + j, SHELL[c])


def mask(s, seed, ox, oy, kind="smile", deep=0, low=None):
    """A face, sixteen grains across: eyes sunk in the dark of their sockets, each with a glimmer that does not match the other, and
    a mouth a little too wide for the head. `kind`: `smile`, the festival's, on whoever has a name; `teeth`, closed and level;
    `shut`; `gape`; `aside`, which looks at something behind you. `deep`: rows the mouth lies lower, on a longer head; `low`: rows the eyes do, under a brim."""
    low = deep * 0.5 if low is None else low
    r_ = lambda k: h(seed + 100, k, 7)
    bruise, dark = (74, 84, 100), (24, 27, 36)
    def over(i, j, c, k):
        old = s.px.get((ox + i, oy + j))
        if old and 0 <= i < 16:
            s.put(ox + i, oy + j, mix(old, c, k))
    blind = int(r_(1) * 3)  # 0 the left is clouded, 1 the right, 2 neither
    for e, cx in enumerate((3.5, 11.5)):
        cy, big = 6.5 + (0.5 if r_(2 + e) > 0.6 else 0.0) + low, 1.5 + 0.45 * r_(4 + e)
        for j in range(2, 16):
            for i in range(16):
                r = math.hypot((i - cx) * 0.92, j - cy)
                if r < 3.6:
                    over(i, j, dark, min(1.0, (3.6 - r) / 1.7) * 0.94)
                if r <= big:
                    ball = (150, 158, 150) if blind == e else (92, 102, 88)
                    s.put(ox + i, oy + j, tuple(v * (0.8 + 0.3 * h(seed + 41, i, j)) for v in ball))
        look = {"aside": (1.0, -0.5)}.get(kind, ((r_(6) - 0.5) * 1.6, 0.5 * (r_(7) > 0.5)))
        px, py = math.floor(cx + look[0] + (0.0 if e else 0.5)), math.floor(cy + look[1])
        if blind != e:
            s.put(ox + px, oy + py, LIT)
            over(px + (1 if e else -1), py, LIT, 0.35)
        else:
            over(px, py, (214, 222, 206), 0.6)
        for i in (-2, -1, 0, 1, 2):  # a heavy lid
            over(math.floor(cx) + i, math.floor(cy) - 2, dark, 0.5)
    for x in (7, 8):
        over(x, 9 + int(low), dark, 0.45)
    y0 = 12 + deep
    if kind == "gape":
        for j in range(-2, 5):
            for i in range(16):
                r = math.hypot((i - 7.5) / 3.4, (j - 1) / 3.0)
                if r <= 1.0 and y0 + j < 16 + deep:
                    s.put(ox + i, oy + y0 + j, (18, 14, 22) if j > -1 or i % 2 else (150, 144, 118))
                elif r <= 1.35:
                    over(i, y0 + j, bruise, 0.6)
        return
    wide = 6.5 if kind == "smile" else 6.0
    for i in range(16):
        out = abs(i - 7.5) / wide
        if out > 1.12:
            continue
        y = y0 + round(-(2.6 if kind == "smile" else 1.1) * max(0.0, out - 0.35) ** 1.5 + (0.4 if (seed % 2) and i > 8 else 0))
        if out > 0.94:
            over(i, y, dark, 0.7), over(i, y - 1, bruise, 0.4)
            continue
        if kind == "shut":
            over(i, y, dark, 0.8), over(i, y + 1, bruise, 0.45)
            continue
        rows_ = 3 if kind == "smile" and out < 0.7 else 2
        over(i, y - 1, bruise, 0.55), over(i, y + rows_, bruise, 0.6)
        for j in range(rows_):
            tooth = mix((198, 194, 164), (128, 118, 86), h(seed + 42, i, j))
            missing = h(seed + 43, i, j) > 0.93
            s.put(ox + i, oy + y + j, (40, 30, 38) if missing else tuple(v * (0.74 if i % 2 else 1.0) * (0.7 if j == 1 else 1.0) for v in tooth))


def skin_of(was):
    """Whether a grain of somebody's day is their skin."""
    skin = was(11 * N, 12 * N)
    return lambda c, far=84: sum(abs(c[i] - skin[i]) for i in range(3)) < far


MOUTHS = {"magnhild": "shut", "bernt": "teeth", "inga": "gape", "a-cousin": "teeth", "a-brother": "aside", "a-neighbour": "shut"}


def face(name):
    """A whole head and its hat's layer, for a head that is worn."""
    who, seed, turned = GUESTS[name]
    was, s = day(who), Sheet(64 * N, 64 * N)
    near = skin_of(was)
    for x, y, side, i, j, a, b, turn in sides(HEAD):
        c = was(x, y)
        s.put(x, y, wet_skin(c, seed, turn, j) if near(c, 84 if who != "sanna" else 40) or side == "front" and j >= 4 else soaked(c, seed, turn, j, turned))
    ox = oy = 8 * N
    mask(s, seed, ox, oy, MOUTHS.get(name, "smile"))
    for x, y, side, i, j, a, b, turn in sides(HEAD):  # gills, low on both sides behind the smile
        if side in ("right", "left"):
            back = i if side == "left" else a - 1 - i
            if 3 <= back <= 10 and 8 <= j <= 14 and back in (4, 7, 10):
                s.put(x, y, (104, 34, 50))
            elif 3 <= back <= 10 and 8 <= j <= 14 and back in (5, 8):
                s.put(x, y, (176, 104, 112))
    for x, y, side, i, j, a, b, turn in sides(HAT):
        c = was(x, y)
        weed = side != "under" and smooth(seed + 50, turn, j / 6, 1.5) > (0.70 if side != "front" else 0.74)
        if side == "front" and j >= (4 if i in range(1, 15) else 9):
            continue  # nothing hides the eyes or the smile
        if weed and (side == "top" or j < 5 + 11 * h(seed + 51, turn, 3)):
            s.put(x, y, tuple(v * (0.8 + 0.4 * h(seed + 52, x, y)) for v in WEED[int(3 * h(seed + 53, turn, j // 3))]))
        elif c[3] > 40 and not near(c, 60):
            s.put(x, y, soaked(c, seed + 3, turn, j, turned))
    for k in range(5):  # barnacles: on the crown, a temple, a cheek's edge
        side = ("top", "right", "left", "back", "front")[k]
        cells = [(x, y) for x, y, sd, i, j, a, b, t in sides(HEAD) if sd == side and 1 <= i < a - 1 and 1 <= j < (b - 1 if side != "front" else 3)]
        x, y = cells[int(h(seed + 60, k, 1) * len(cells))]
        shell(s, x, y, seed)
    return s


def clothes(s, x, y, side, i, j, a, b, turn, seed, over):
    """What the sea has hung on a jacket or a leg: weed in strands, a shell, a tear with wet skin in it."""
    if side in ("top", "under"):
        return
    if smooth(seed + 70, turn, j / 9, 1.7) > 0.74 and j > 24 * 0.15 * h(seed + 71, turn, 1) and j < 26 * (0.45 + 0.6 * h(seed + 72, turn, 2)):
        over.put(x, y, tuple(v * (0.75 + 0.45 * h(seed + 73, x, y)) for v in WEED[int(3 * h(seed + 74, turn, j // 4))]))


def shells(s, box, seed, n):
    cells = [(x, y) for x, y, side, i, j, a, b, t in sides(box) if side not in ("top", "under") and 1 <= i < a - 1 and 1 <= j < b - 1]
    for k in range(n):
        shell(s, *cells[int(h(seed + 80, k, box[0]) * len(cells))], seed)


def coat(who, seed):
    """Somebody's own jacket and sleeves, soaked, for the armour sheet (64x32 of the game's cells): the napkin still on."""
    was, s = day(who), Sheet(64 * N, 32 * N)
    for box, part in ((BODY, "body"), (ARM, "arm")):
        for x, y, side, i, j, a, b, turn in sides(box):
            c = under(was, who, part, side, i, j)
            bare = part == "arm" and (j >= 18 and side != "top" or side == "under" or skin_of(was)(c, 60))
            s.put(x, y, wet_skin(c, seed, turn, j) if bare else mix(soaked(c, seed, turn, j), c, 0.35))
            clothes(s, x, y, side, i, j, a, b, turn, seed, s)
    bib(s, seed)
    shells(s, BODY, seed, 4), shells(s, ARM, seed, 3)
    return s


def bib(s, seed):
    """The napkin of the long table, gone the colour of the harbour."""
    ox, oy = 20 * N, 20 * N
    for j in range(0, 17):
        for i in range(2, 14):
            if j > 13 and not 4 <= i <= 11:
                continue
            c = mix((176, 180, 160), (112, 128, 112), smooth(seed + 90, i, j / 3, 2.0))
            if j in (13, 14) and i % 2 == 0:
                c = (138, 40, 44)
            if i in (4, 9) and j > 2:
                c = mix(c, (96, 108, 100), 0.5)
            s.put(ox + i, oy + j, c)


def shirt(seed=30):
    """The shirt of everybody else: (what the dye colours, what it does not)."""
    s, over = Sheet(64 * N, 32 * N), Sheet(64 * N, 32 * N)
    for box in (BODY, ARM):
        for x, y, side, i, j, a, b, turn in sides(box):
            k = 0.62 + 0.3 * smooth(seed, turn, j / 5, 2.0) - (0.12 if box is BODY and side == "front" and i in (7, 8) else 0)
            if box is ARM and (j >= 18 and side not in ("top",) or side == "under"):
                over.put(x, y, wet_skin((178, 178, 178), seed, turn, j))
                continue
            s.put(x, y, (232 * k,) * 3)
            if box is BODY and side not in ("top", "under") and j in (20, 21):  # a sash of the festival's red
                over.put(x, y, mix((150, 44, 42), (70, 40, 38), smooth(seed + 5, turn, j, 2.0)))
            if box is ARM and side not in ("top", "under") and j in (16, 17):  # embroidered cuffs
                over.put(x, y, (190, 178, 130) if turn % 2 else (134, 44, 44))
            clothes(s, x, y, side, i, j, a, b, turn, seed, over)
    bib(over, seed)
    for box, n in ((BODY, 5), (ARM, 3)):
        cells = [(x, y) for x, y, side, i, j, a, b, t in sides(box) if side not in ("top", "under", "front") and 1 <= i < a - 1 and 1 <= j < 15]
        for k in range(n):
            x, y = cells[int(h(seed + 81, k, box[0]) * len(cells))]
            for p, q, c in ((0, 0, 0), (1, 0, 1), (0, 1, 1), (1, 1, 2), (2, 1, 1), (2, 2, 2)):
                over.put(x + p, y + q, SHELL[c])
    return s, over


def figure(seed, who=None, arms=(ARM,), legs=(LEG,)):
    """What is under the jackets: wet skin, and the good trousers and boots, or somebody's own clothes from head to foot."""
    was, s = day(who) if who else None, Sheet(64 * N, 64 * N)
    if not who:
        for x, y, side, i, j, a, b, turn in sides(HEAD):
            s.put(x, y, wet_skin((180, 180, 180), seed, turn, j))
        mask(s, seed, 8 * N, 8 * N)
    for box in (BODY, *arms, *legs):
        slim = box[2] == 3
        for x, y, side, i, j, a, b, turn in sides(box):
            leg, arm = box in legs, box in arms
            if was:
                c = under(was, who, "leg" if leg else "arm" if arm else "body", side, i, j, slim)
                c = wet_skin(c, seed, turn, j) if arm and skin_of(was)(c, 60) else mix(soaked(c, seed, turn, j), c, 0.35)
            else:
                c = (74, 70, 84) if leg else (150, 146, 132)
                if leg and j >= 17:
                    c = (72, 52, 38)
                c = soaked(tuple(v * 1.6 for v in c), seed, turn, j)
            if arm and (j >= 18 or side == "under"):
                c = wet_skin((178, 178, 178), seed, turn, j)
            s.put(x, y, c)
            clothes(s, x, y, side, i, j, a, b, turn, seed, s)
        shells(s, box, seed, 2)
    if was:
        bib(s, seed)
    return s


def under(was, who, part, side, i, j, slim=None):
    """The grain of somebody's day clothes, jacket over shirt, at a place on a box of their right side."""
    u, v, w, hh, d = {"body": BODY, "arm": ARM, "leg": LEG}[part]
    if part == "arm" and faces.TABLE[who][0] == "slim":
        w = 3
    x0, y0 = {"right": (u, v + d), "front": (u + d, v + d), "left": (u + d + w, v + d), "back": (u + 2 * d + w, v + d), "top": (u + d, v), "under": (u + d + w, v)}[side]
    x, y = x0 * N + min(i, (w if side in ("front", "back", "top", "under") else d) * N - 1), y0 * N + j
    c, over = was(x, y), was(x, y + 16 * N)
    return over if over[3] > 100 else c


def whole(name):
    """Somebody of the long table from head to foot, for the moment the town falls and for whoever still sits there."""
    who, seed, _ = GUESTS[name]
    a = 3 if faces.TABLE[who][0] == "slim" else 4
    s = figure(seed, who, ((40, 16, a, 12, 4), (32, 48, a, 12, 4)), (LEG, (16, 48, 4, 12, 4)))
    s.px.update(face(name).px)
    return s


# --- the five with a name ---------------------------------------------------------------
# Their own figure, on the longer body with a robe and a hat's brim, one sheet to a trade: known from across the square by outline and
# colour. What they wear is what they wore: nothing of it is the game's own.

V = {"head": (0, 0, 8, 10, 8), "hat": (32, 0, 8, 10, 8), "body": (16, 20, 8, 12, 6), "robe": (0, 38, 8, 20, 6), "arm": (44, 22, 4, 12, 4), "leg": (0, 22, 4, 12, 4)}
RIM = (30, 47, 16, 16, 1)
STRAW, HIDE, GOLD, RED = (196, 158, 78), (112, 76, 46), (206, 164, 62), (168, 40, 38)
FIVE = {  # trade: (who, hair, coat, what they are known by)
    "fisherman": ("hanne", (150, 62, 28), (44, 118, 120), "straw"), "weaponsmith": ("torvald", (46, 38, 34), HIDE, "hides"),
    "cleric": ("brann", (40, 38, 46), (112, 48, 118), "gold"), "butcher": ("sigurd", (132, 104, 62), (206, 200, 186), "band"),
    "cartographer": ("tove", (142, 118, 66), (150, 132, 92), "lens")}


def five(trade):
    name, hair, coat_, known = FIVE[trade]
    seed, s = GUESTS[name][1], Sheet(64 * N, 64 * N)
    beard = name in ("torvald", "brann")
    for x, y, side, i, j, a, b, turn in sides(V["head"]):
        front = side == "front"
        hairy = side in ("top", "back") or not front and side != "under" and (j < 9 or (i < a * 0.55 if side == "right" else i > a * 0.45)) or front and j < 3
        if name == "hanne" and side in ("right", "left"):
            hairy = True
        s.put(x, y, soaked(tuple(v * (0.8 + 0.4 * h(seed + 8, turn, j // 4)) for v in hair), seed, turn, j) if hairy else wet_skin((180, 180, 180), seed, turn, j))
    mask(s, seed, 8 * N, 8 * N, "smile", *((4, 5) if known == "straw" else (1,)))
    for x, y, side, i, j, a, b, turn in sides(V["head"]):
        if beard and (side == "front" and (j >= 17 or j >= 11 and (i < 2 or i > 13)) or side in ("right", "left") and j >= 12 and (i >= a * 0.55 if side == "right" else i <= a * 0.45)):
            s.put(x, y, soaked(tuple(v * (0.75 + 0.6 * h(seed + 9, turn, j // 3)) for v in hair), seed, turn, j))
        gill = a - 1 - i if side == "right" else i
        if not beard and side in ("right", "left") and name != "hanne" and 10 <= j <= 17 and gill in (2, 4, 6):
            s.put(x, y, (96, 40, 54))
    for x, y, side, i, j, a, b, turn in sides(V["hat"]):  # what is on their heads
        weed = smooth(seed + 50, turn, j / 7, 1.4) > 0.74 and side not in ("under", "front")
        c = None
        if known == "straw" and (side == "top" or side != "under" and j < 6):
            c = tuple(v * (0.7 + 0.25 * ((i + j) % 2) + 0.1 * h(seed, x, y)) for v in STRAW)
            c = (110, 40, 36) if side != "top" and j in (4, 5) else c
        elif known == "hides" and side not in ("top", "under") and 2 <= j < 6 or known == "hides" and side == "top" and min(i, j, a - 1 - i, b - 1 - j) < 3:
            c = WEED[int(3 * h(seed + 53, turn, j))] if h(seed + 5, turn // 2, j) > 0.35 else tuple(v * 0.8 for v in HIDE)
        elif known == "band" and side not in ("top", "under") and 2 <= j < 6:
            c = tuple(v * (0.8 + 0.3 * smooth(seed, turn, j, 2.0)) for v in RED)
        elif known == "lens" and side not in ("top", "under") and 3 <= j < 5:
            c = (92, 58, 36)
        elif known == "gold" and side not in ("top", "under") and j in (3, 4):
            c = GOLD if turn % 6 not in (2, 3) or j == 3 else (70, 160, 150)
        if known == "lens" and side == "front":
            r = math.hypot(i - 11.5, j - 8.0)
            c = GOLD if 2.2 < r <= 3.5 else c
        if c:
            s.put(x, y, mix(c, (40, 70, 60), 0.22))
        elif weed and j < 14:
            s.put(x, y, WEED[int(3 * h(seed + 53, turn, j // 3))])
    if known == "straw":
        for x, y, side, i, j, a, b, turn in sides(RIM):
            edge = side in ("front", "back") and min(i, j, a - 1 - i, b - 1 - j) < 1
            if edge and h(seed + 6, i, j) > 0.7:
                continue
            c = tuple(v * (0.62 + 0.25 * ((i // 2 + j // 2) % 2) + 0.12 * h(seed, x, y)) for v in STRAW)
            c = WEED[int(3 * h(seed + 54, i // 2, j))] if side in ("front", "back") and smooth(seed + 55, i, j, 2.5) > 0.72 else c
            s.put(x, y, mix(c, (40, 70, 60), 0.18))
    for part in ("body", "robe", "arm", "leg"):
        for x, y, side, i, j, a, b, turn in sides(V[part]):
            c, front = coat_, side == "front"
            if part == "arm" and (j >= 17 or side == "under"):
                s.put(x, y, wet_skin((178, 178, 178), seed, turn, j))
                continue
            if part == "leg":
                c = (70, 62, 60) if j < 16 else (58, 42, 34)
            if known == "straw" and part in ("body", "robe"):
                c = (176, 132, 62) if j >= 24 else (206, 200, 180) if front and 6 <= i <= 9 and j < 18 else c
                c = (112, 70, 40) if j in (22, 23) else c
            if known == "hides" and part in ("body", "robe"):
                c = tuple(v * (0.62 if smooth(seed + 3, turn / 2, j / 2, 2.2) > 0.5 else 1.1) for v in HIDE)
                c = (44, 34, 30) if j in (20, 21) or front and i in (3, 12) and j < 20 else c
            if known == "gold":
                c = GOLD if part == "robe" and (j in (20, 21) or j >= b - 3 and (turn + j) % 4 < 3) or part != "leg" and front and i in (7, 8) and j < 20 or part == "arm" and j in (14, 15) else c
            if known == "band" and part in ("body", "robe"):
                c = RED if j in (18, 19) or part == "robe" and j in (b - 5, b - 4) else (222, 218, 204) if front and 2 <= i <= 13 else (120, 92, 74)
                c = mix(c, (118, 48, 42), 0.6) if front and smooth(seed + 7, i, j, 2.2) > 0.72 else c
            if known == "lens" and part in ("body", "robe") and side in ("front", "back") and abs(i * 1.25 - j) < 2 and j < 22:
                c = (92, 50, 32)
            s.put(x, y, mix(soaked(c, seed, turn, j), c, 0.5))
            clothes(s, x, y, side, i, j, a, b, turn, seed, s)
    if known in ("straw", "lens"):
        for j in range(0, 9):  # the napkin, tucked in at the neck
            for i in range(5 + (j > 6), 11 - (j > 6)):
                for u, v in ((22, 26), (6, 44)):
                    s.put(u * N + i, v * N + j, (128, 38, 40) if j == 7 and i % 2 else mix((186, 190, 170), (124, 138, 120), h(seed + 90, i, j)))
    for box, n in (("robe", 5), ("arm", 3), ("leg", 1)):
        shells(s, V[box], seed, n)
    return s


# armour pictures nobody else in the town wears: (the game's, its name here, what is on it)
COATS = {"iron": "bernt"}
DYES = [0x466EA0, 0xAA7832, 0x608250, 0x963C3C, 0xB4AA96, 0x6E5082, 0x3C6E6E, 0x8C6450]
CROWD = [k for k in GUESTS if k not in ("hanne", "torvald", "brann", "sigurd", "tove", "maren")]
PICTURES = {"night-body": "entity/zombie/zombie", "night-no-badge": "entity/zombie_villager/profession_level/stone",
            "night-no-body": "entity/zombie_villager/zombie_villager", "night-no-home": "entity/zombie_villager/type/swamp", "night-swimmer": "entity/zombie/drowned",
            "night-shirt": "entity/equipment/humanoid/leather", "night-shirt-wet": "entity/equipment/humanoid/leather_overlay",
            **{"night-" + who: "entity/equipment/humanoid/" + sheet for sheet, who in COATS.items()},
            **{"night-" + who: "entity/zombie_villager/profession/" + trade for trade, (who, *_) in FIVE.items()}}


def head(name):
    return {"item": "minecraft:player_head", "components": {"minecraft:profile": {"texture": "delvewright:npc/%s/%s-sea" % (NAME, name)}}}


def dressed(k):
    """The k-th of a crowd: a face and a shirt, so that neighbours never share either."""
    return {"head": head(CROWD[k % len(CROWD)]), "chest": {"item": "minecraft:leather_chestplate", "components": {"minecraft:dyed_color": DYES[k * 3 % len(DYES)]}}}


def write():
    for name in GUESTS:
        face(name).save("skins", name + "-sea")
    for none in ("badge", "body", "home"):  # the five are painted whole on their trade; the rest of the game's own body is empty
        Sheet(64, 64).save("textures", "night-no-" + none)
    figure(40).save("textures", "night-body")
    for trade, (who, *_) in FIVE.items():
        five(trade).save("textures", "night-" + who)
    figure(41, None, (ARM, (32, 48, 4, 12, 4)), (LEG, (16, 48, 4, 12, 4))).save("textures", "night-swimmer")
    shirt_, wet = shirt()
    shirt_.save("textures", "night-shirt"), wet.save("textures", "night-shirt-wet")
    for who in COATS.values():
        coat(GUESTS[who][0], GUESTS[who][1] + (12 if who == "bernt" else 0)).save("textures", "night-" + who)
