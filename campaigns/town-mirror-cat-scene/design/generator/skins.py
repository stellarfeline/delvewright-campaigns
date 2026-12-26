"""The guests at the table: the town's own skins, a napkin tied on, a smile; and
the same faces when the smile has gone. Read from the festival's skins (original
Delvewright assets), written to this campaign's `skins/`."""
import os, struct, zlib
from place import CAMPAIGN, ROOT

FROM = os.path.join(ROOT, "campaigns", "foot-of-the-mountain", "skins")
TABLE_GUESTS = {"agathe": "slim", "bernt": "wide", "elin": "slim", "inga": "slim", "kettil": "wide",
                "magnhild": "slim", "oskar": "wide", "runa": "slim", "vidar": "wide"}
WHITE, FOLD, RED = (236, 234, 226, 255), (206, 204, 200, 255), (176, 44, 44, 255)


def read(path):
    raw = open(path, "rb").read()
    at, data = 8, b""
    while at < len(raw):
        n, k = struct.unpack(">I4s", raw[at:at + 8])
        body = raw[at + 8:at + 8 + n]
        if k == b"IHDR":
            w, hh, depth, colour = struct.unpack(">IIBB", body[:10])
        elif k == b"IDAT":
            data += body
        at += 12 + n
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


def write():
    os.makedirs(os.path.join(CAMPAIGN, "skins"), exist_ok=True)
    for name in TABLE_GUESTS:
        w, hh, rows = read(os.path.join(FROM, name + ".png"))

        def put(x, y, c):
            rows[y][x * 4:x * 4 + 4] = bytes(c)

        def get(x, y):
            return tuple(rows[y][x * 4:x * 4 + 4])

        # the napkin, on the jacket's layer: tied at the neck, a bib to the waist
        for y in range(36, 45):
            for x in range(20, 28):
                if y < 43 or 21 <= x <= 26:
                    put(x, y, FOLD if x in (22, 25) and y > 37 else WHITE)
        for x in (22, 23, 24, 25):
            put(x, 42, RED)
        skin = get(11, 12)
        dark = tuple(int(v * 0.45) for v in skin[:3]) + (255,)
        teeth = (240, 236, 224, 255)
        keep = [bytearray(r) for r in rows]
        for x in range(9, 15):  # a wide smile, on the hat's layer so that a beard does not hide it
            put(x + 32, 14, dark if x in (9, 14) else teeth)
        put(9 + 32, 13, dark)
        put(14 + 32, 13, dark)
        write_png(os.path.join(CAMPAIGN, "skins", name + "-smiling.png"), w, hh, rows)
        rows[:] = keep
        for x in (9, 13):  # eyes wide, mouth open
            for dx in (0, 1):
                put(x + dx + 32, 11, teeth)
                put(x + dx + 32, 12, teeth)
        put(10 + 32, 12, (20, 20, 24, 255))
        put(13 + 32, 12, (20, 20, 24, 255))
        for x in (11, 12):
            put(x + 32, 14, dark)
            put(x + 32, 15, dark)
        write_png(os.path.join(CAMPAIGN, "skins", name + "-staring.png"), w, hh, rows)


if __name__ == "__main__":
    write()
