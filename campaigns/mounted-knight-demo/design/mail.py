"""The dark mail he wears under his plate: an original picture that stands for the bare wood of the armour stand he is drawn with."""
import os
import struct
import zlib

from documents import ROOT


def paint(side=64):
    rows = b""
    for y in range(side):
        rows += b"\0"
        for x in range(side):
            v = 30 + (9 if (x + y) % 2 else 0) + (5 if (x * 7 + y * 13) % 5 == 0 else 0)
            rows += bytes((v, v - 1, v + 4, 255))
    chunk = lambda kind, data: struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    path = os.path.join(ROOT, "textures", "dark-mail.png")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", side, side, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))
    return {"id": "dark-mail", "replaces": "minecraft:entity/armorstand/wood", "license": {"source": "original", "spdx": "original", "note": "Original picture painted by design/mail.py."}}
