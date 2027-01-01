"""The pictures of him, all original. The dark mail under his plate stands for the bare wood of the armour stand he is drawn with. The phantoms are
drawn by gold armour alone, on bodies nobody sees, and gold is painted here as pale mist with every second point left out, so that one sees through it."""
import os
import struct
import zlib

from documents import ROOT


def picture(name, replaces, wide, high, colour):
    rows = b"".join(b"\0" + b"".join(bytes(colour(x, y)) for x in range(wide)) for y in range(high))
    chunk = lambda kind, data: struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))
    path = os.path.join(ROOT, "textures", name + ".png")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", wide, high, 8, 6, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b""))
    return {"id": name, "replaces": "minecraft:" + replaces, "license": {"source": "original", "spdx": "original", "note": "Original picture painted by design/mail.py."}}


def mail(x, y):
    v = 30 + (9 if (x + y) % 2 else 0) + (5 if (x * 7 + y * 13) % 5 == 0 else 0)
    return v, v - 1, v + 4, 255


def mist(x, y):
    v = (x * 5 + y * 11) % 7 * 5
    return (150 + v, 205 + v // 2, 235 + v // 3, 255) if (x + y) % 2 else (0, 0, 0, 0)


def shaft(x, y):
    """The phantom's weapon, as the game lays a spear's picture: point high on the left, butt low on the right."""
    along, off = (x + y) / 2, abs(x - y)
    wide = 1 if along > 8 else 3 if along > 2 else 2
    return (190, 228, 250, 150) if off <= wide else (0, 0, 0, 0)


def paint():
    return [picture("dark-mail", "entity/armorstand/wood", 64, 64, mail),
            picture("mist-horse", "entity/equipment/horse_body/gold", 64, 64, mist),
            picture("mist-plate", "entity/equipment/humanoid/gold", 64, 32, mist),
            picture("mist-legs", "entity/equipment/humanoid_leggings/gold", 64, 32, mist),
            picture("mist-spear", "item/golden_spear_in_hand", 32, 32, shaft)]
