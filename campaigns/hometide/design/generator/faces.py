"""The townsfolk's three faces, painted from the festival's skins (this project's own): at supper their own; when the party
wakes, a napkin tied on and a smile; and what is under it, once the town falls."""
import os, struct, zlib
from dsl import CAMPAIGN

FROM = os.path.join(os.path.dirname(CAMPAIGN), "foot-of-the-mountain", "skins")
# who: (arms, the name they go by)
TABLE = {"hedda": ("slim", "Maren"), "elin": ("slim", "Hanne"), "oskar": ("wide", "Sigurd"), "vidar": ("wide", "Brann"),
         "magnhild": ("slim", None), "bernt": ("wide", None), "sanna": ("slim", "Tove"), "torvald": ("wide", "Torvald"),
         "inga": ("slim", None)}
FACES = ("smiling", "peeled")
WHITE, FOLD, RED, TEETH = (236, 234, 226), (206, 204, 200), (176, 44, 44), (240, 236, 224)


def read(path):
    with open(path, "rb") as f:
        raw = f.read()
    i, data = 8, b""
    while i < len(raw):
        n, kind = struct.unpack(">I4s", raw[i:i + 8])
        body = raw[i + 8:i + 8 + n]
        if kind == b"IHDR":
            w, hh, depth, colour = struct.unpack(">IIBB", body[:10])
        elif kind == b"IDAT":
            data += body
        i += 12 + n
    assert (depth, colour) == (8, 6), path
    data, rows, prev = zlib.decompress(data), [], bytearray(w * 4)
    for y in range(hh):
        f, line = data[y * (w * 4 + 1)], bytearray(data[y * (w * 4 + 1) + 1:(y + 1) * (w * 4 + 1)])
        for i in range(w * 4):
            a, b, c = (line[i - 4] if i > 3 else 0), prev[i], (prev[i - 4] if i > 3 else 0)
            q = a + b - c
            p = [0, a, b, (a + b) // 2, min((abs(q - a), 0, a), (abs(q - b), 1, b), (abs(q - c), 2, c))[2]][f]
            line[i] = (line[i] + p) & 255
        rows.append(line)
        prev = line
    return w, hh, rows


def write_png(path, w, hh, rows):
    def chunk(k, b):
        return struct.pack(">I", len(b)) + k + b + struct.pack(">I", zlib.crc32(k + b))
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, hh, 8, 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(b"".join(b"\0" + bytes(r) for r in rows), 9)) + chunk(b"IEND", b""))


def put(rows, x, y, c):
    rows[y][x * 4:x * 4 + 4] = bytes(c) + b"\xff"


def napkin(rows):
    """Tied at the neck, a bib to the waist, on the jacket's layer."""
    for y in range(36, 45):
        for x in range(20, 28):
            if y < 43 or 21 <= x <= 26:
                put(rows, x, y, FOLD if x in (22, 25) and y > 37 else WHITE)
    for x in (22, 23, 24, 25):
        put(rows, x, 42, RED)


def mouth(rows, dark, wide):
    """On the hat's layer, so that a beard does not hide it."""
    for x in range(9 - wide, 15 + wide):
        put(rows, x + 32, 14, dark if x in (9 - wide, 14 + wide) else TEETH)
    for x in (9 - wide, 14 + wide):
        put(rows, x + 32, 13, dark)


def smiling(rows):
    skin = rows[12][11 * 4:11 * 4 + 3]
    napkin(rows)
    mouth(rows, tuple(int(v * 0.45) for v in skin), 0)


def peeled(rows):
    """All the colour runs out of them, the face goes smooth as wet clay, and only the smile stays, wider than it was."""
    for y, line in enumerate(rows):
        for x in range(len(line) // 4):
            r, g, b, a = line[x * 4:x * 4 + 4]
            if a:
                v = 0.3 * r + 0.55 * g + 0.15 * b
                run = 0.82 if (x * 7 + y // 5 * 3) % 11 < 3 else 1.0  # water, down everything
                line[x * 4:x * 4 + 3] = bytes(int(min(255, (v * 0.6 + 34) * k * run)) for k in (0.94, 1.0, 0.92))
    for y in range(8, 16):
        for x in range(8, 16):
            shade = 0.84 + 0.04 * (abs(x - 11.5) + abs(y - 11.5) * 0.8)
            put(rows, x, y, tuple(int(v * shade) for v in (190, 192, 176)))
            rows[y][(x + 32) * 4:(x + 32) * 4 + 4] = bytes(4)
    napkin(rows)
    mouth(rows, (30, 30, 28), 1)


def write():
    d = os.path.join(CAMPAIGN, "skins")
    os.makedirs(d, exist_ok=True)
    for who in TABLE:
        with open(os.path.join(FROM, who + ".png"), "rb") as f, open(os.path.join(d, who + ".png"), "wb") as out:
            out.write(f.read())
        for face, paint in (("smiling", smiling), ("peeled", peeled)):
            w, hh, rows = read(os.path.join(FROM, who + ".png"))
            paint(rows)
            write_png(os.path.join(d, "%s-%s.png" % (who, face)), w, hh, rows)


def actors(where):
    """Bodies nobody ever sees stand: a face ships only with a declaration that names it."""
    write()
    return [{"id": "actor/%s-%s" % (w, f), "entity": "minecraft:mannequin", "anchor": "anchor/" + where,
             "skin": {"model": m, "texture_id": w if f == "plain" else "%s-%s" % (w, f)}}
            for w, (m, _) in TABLE.items() for f in FACES + (("plain",) if w in ("magnhild", "bernt", "inga") else ())]
