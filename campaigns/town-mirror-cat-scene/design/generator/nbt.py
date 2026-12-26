"""A structure template read and written with every tag's type kept.

Values are `(tag type, payload)` pairs; a list payload is `(element type, [payloads])`.
The writer is deterministic: the gzip header carries no name and no time.
"""
import gzip, io, struct

END, BYTE, SHORT, INT, LONG, FLOAT, DOUBLE, BYTES, STR, LIST, COMP, INTS, LONGS = range(13)
_F = {BYTE: "b", SHORT: "h", INT: "i", LONG: "q", FLOAT: "f", DOUBLE: "d"}


def read(path):
    raw = open(path, "rb").read()
    if raw[:2] == b"\x1f\x8b":
        raw = gzip.decompress(raw)
    return parse(raw)


def parse(raw):
    s = io.BytesIO(raw)

    def num(f):
        return struct.unpack(">" + f, s.read(struct.calcsize(f)))[0]

    def text():
        return s.read(num("H")).decode("utf-8")

    def body(t):
        if t in _F:
            return num(_F[t])
        if t == STR:
            return text()
        if t == LIST:
            e = num("b")
            return (e, [body(e) for _ in range(num("i"))])
        if t == COMP:
            out = {}
            while (k := num("b")) != END:
                name = text()
                out[name] = (k, body(k))
            return out
        n = num("i")
        if t == BYTES:
            return s.read(n)
        return [num("i" if t == INTS else "q") for _ in range(n)]

    t = num("b")
    text()
    return body(t)


def write(path, root):
    s = io.BytesIO()

    def num(f, v):
        s.write(struct.pack(">" + f, v))

    def text(v):
        b = v.encode("utf-8")
        num("H", len(b))
        s.write(b)

    def body(t, v):
        if t in _F:
            num(_F[t], v)
        elif t == STR:
            text(v)
        elif t == LIST:
            num("b", v[0])
            num("i", len(v[1]))
            for x in v[1]:
                body(v[0], x)
        elif t == COMP:
            for k in v:
                num("b", v[k][0])
                text(k)
                body(*v[k])
            num("b", END)
        else:
            num("i", len(v))
            if t == BYTES:
                s.write(v)
            else:
                for x in v:
                    num("i" if t == INTS else "q", x)

    num("b", COMP)
    text("")
    body(COMP, root)
    with open(path, "wb") as f:
        with gzip.GzipFile(filename="", mode="wb", fileobj=f, mtime=0, compresslevel=9) as z:
            z.write(s.getvalue())


def cells(root):
    """`{(x, y, z): (state string, block entity or None)}` of a template."""
    pal = []
    for p in root["palette"][1][1]:
        name = p["Name"][1]
        props = p.get("Properties")
        if props:
            name += "[" + ",".join(f"{k}={v[1]}" for k, v in sorted(props[1].items())) + "]"
        pal.append(name)
    return {
        tuple(b["pos"][1][1]): (pal[b["state"][1]], b.get("nbt"))
        for b in root["blocks"][1][1]
    }


def template(size, blocks, data_version):
    """The template of `blocks`, in y, z, x order with a sorted palette."""
    names = sorted({v[0] for v in blocks.values()})
    index = {n: i for i, n in enumerate(names)}
    palette = []
    for n in names:
        base, _, props = n.partition("[")
        entry = {"Name": (STR, base)}
        if props:
            entry["Properties"] = (COMP, {
                k: (STR, v) for k, v in (kv.split("=") for kv in props[:-1].split(","))})
        palette.append(entry)
    rows = []
    for pos in sorted(blocks, key=lambda p: (p[1], p[2], p[0])):
        name, data = blocks[pos]
        row = {"pos": (LIST, (INT, list(pos))), "state": (INT, index[name])}
        if data:
            row["nbt"] = data
        rows.append(row)
    return {
        "DataVersion": (INT, data_version),
        "size": (LIST, (INT, list(size))),
        "palette": (LIST, (COMP, palette)),
        "blocks": (LIST, (COMP, rows)),
        "entities": (LIST, (COMP, [])),
    }
