"""Cut the boxes the town's two states are worked out from: `python3 cut.py <world directory>`.

The world is the one a build lays (`validation/worlds/at-load`) with no `dress-*` batch and no story prop in it. Run it
again only when the festival's own ground changes."""
import array, glob, gzip, json, os, struct, sys, zlib
import nbt
from cells import SOURCE

BOXES = {"town": ((66, 50, 205), (224, 134, 530)), "castle": ((165, 158, 38), (275, 216, 164)),
         "sea": ((66, 50, 531), (240, 74, 660))}


def chunks(world):
    for path in sorted(glob.glob(os.path.join(world, "region", "*.mca"))):
        with open(path, "rb") as f:
            raw = f.read()
        for i in range(1024):
            off = int.from_bytes(raw[i * 4:i * 4 + 3], "big") * 4096
            if off:
                n, kind = struct.unpack(">IB", raw[off:off + 5])
                yield (zlib.decompress if kind == 2 else gzip.decompress)(raw[off + 5:off + 4 + n])


def cut(world):
    out = {n: ([b - a + 1 for a, b in zip(lo, hi)], lo, hi) for n, (lo, hi) in BOXES.items()}
    cells = {n: array.array("H", bytes(2 * s[0] * s[1] * s[2])) for n, (s, _, _) in out.items()}
    palettes = {n: {"air": 0} for n in out}
    for raw in chunks(world):
        c = nbt.parse(raw)
        X, Z = c["xPos"][1] * 16, c["zPos"][1] * 16
        for n, (size, lo, hi) in out.items():
            if X > hi[0] or X + 15 < lo[0] or Z > hi[2] or Z + 15 < lo[2]:
                continue
            pal, a = palettes[n], cells[n]
            for sec in c["sections"][1][1]:
                Y = sec["Y"][1] * 16
                if "block_states" not in sec or Y > hi[1] or Y + 15 < lo[1]:
                    continue
                st, ids = sec["block_states"][1], []
                for p in st["palette"][1][1]:
                    s = p["Name"][1].removeprefix("minecraft:")
                    if "Properties" in p:
                        s += "[" + ",".join("%s=%s" % (k, v[1]) for k, v in sorted(p["Properties"][1].items())) + "]"
                    ids.append(pal.setdefault(s, len(pal)))
                bits = max(4, (len(ids) - 1).bit_length())
                per, data = 64 // bits, st["data"][1] if "data" in st else None
                for y in range(max(Y, lo[1]), min(Y + 15, hi[1]) + 1):
                    for z in range(max(Z, lo[2]), min(Z + 15, hi[2]) + 1):
                        for x in range(max(X, lo[0]), min(X + 15, hi[0]) + 1):
                            i = ((y - Y) * 16 + z - Z) * 16 + x - X
                            v = ids[data[i // per] >> bits * (i % per) & (1 << bits) - 1] if data else ids[0]
                            a[((x - lo[0]) * size[1] + y - lo[1]) * size[2] + z - lo[2]] = v
    os.makedirs(SOURCE, exist_ok=True)
    for n, (size, lo, _) in out.items():
        with open(os.path.join(SOURCE, n + ".cells"), "wb") as f:
            f.write(json.dumps({"lo": list(lo), "size": size, "palette": list(palettes[n])}).encode() + b"\n")
            f.write(zlib.compress(cells[n].tobytes(), 9))


if __name__ == "__main__":
    cut(sys.argv[1])
