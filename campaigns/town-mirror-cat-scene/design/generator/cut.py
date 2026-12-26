"""Cut the square out of the festival's written world, once.

    delvec --prefabs prefabs written-world campaigns/foot-of-the-mountain -o <world>
    python3 cut.py <world>

It writes `design/source/square.nbt`, which `make.py` reads: the cut is kept so
that the level is remade without building the whole festival.
"""
import io, os, struct, sys, zlib
import nbt
from place import CAMPAIGN, ORG, SIZE


def chunk(path, cx, cz, cache={}):
    if path not in cache:
        cache[path] = open(path, "rb").read()
    raw = cache[path]
    at = 4 * ((cx & 31) + 32 * (cz & 31))
    loc = struct.unpack(">I", raw[at:at + 4])[0]
    if not loc:
        return None
    o = (loc >> 8) * 4096
    n, kind = struct.unpack(">IB", raw[o:o + 5])
    body = raw[o + 5:o + 4 + n]
    return nbt.parse(zlib.decompress(body) if kind == 2 else body)


def main(world):
    out = {}
    x0, y0, z0 = ORG
    x1, y1, z1 = (o + s - 1 for o, s in zip(ORG, SIZE))
    for cx in range(x0 >> 4, (x1 >> 4) + 1):
        for cz in range(z0 >> 4, (z1 >> 4) + 1):
            c = chunk(os.path.join(world, "region", f"r.{cx >> 5}.{cz >> 5}.mca"), cx, cz)
            if c is None:
                continue
            for s in c["sections"][1][1]:
                sy = s["Y"][1]
                if "block_states" not in s or not y0 >> 4 <= sy <= y1 >> 4:
                    continue
                st = s["block_states"][1]
                names = []
                for p in st["palette"][1][1]:
                    n = p["Name"][1]
                    if "Properties" in p:
                        n += "[" + ",".join(f"{k}={v[1]}" for k, v in sorted(p["Properties"][1].items())) + "]"
                    names.append(n)
                bits = max(4, (len(names) - 1).bit_length())
                data = st["data"][1] if "data" in st else None
                per, mask = 64 // bits, (1 << bits) - 1
                for i in range(4096):
                    x, z, y = cx * 16 + (i & 15), cz * 16 + (i >> 4 & 15), sy * 16 + (i >> 8)
                    if not (x0 <= x <= x1 and y0 <= y <= y1 and z0 <= z <= z1):
                        continue
                    k = (data[i // per] >> (i % per * bits)) & mask if data else 0
                    if names[k] != "minecraft:air":
                        out[(x - x0, y - y0, z - z0)] = (names[k], None)
    d = os.path.join(CAMPAIGN, "design", "source")
    os.makedirs(d, exist_ok=True)
    nbt.write(os.path.join(d, "square.nbt"), nbt.template(SIZE, out, 4671))
    print(len(out), "cells")


if __name__ == "__main__":
    main(sys.argv[1])
