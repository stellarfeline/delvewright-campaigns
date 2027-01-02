"""Writes the whole campaign from `combat_numbers.py`: python3 design/make.py"""
import os

import documents
import field
import fight
import look
import out

out.clear()
fight.write()
field.write()
look.pack()
documents.documents()
for name, lines in {"fresh": ["scoreboard objectives add cs dummy", "scoreboard players set #door cs 1"],   # what the engine is given to read: the one function its documents run, and the place the others name
                    "places": ["scoreboard objectives add cs dummy", "execute positioned {{pos:%s}} run scoreboard players set #place cs 0" % documents.CAMPED]}.items():
    path = os.path.join(out.ROOT, "content", "function", "fight", name + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as h:
        h.write("\n".join(lines) + "\n")
out.dump(("..", "minecraft", "tags", "damage_type", "bypasses_cooldown.json"), {"values": [out.NAME + ":blow"]})
out.dump(("..", "minecraft", "tags", "damage_type", "no_knockback.json"), {"values": [out.NAME + ":blow", out.NAME + ":beam"]})
print("%d functions, %d lines" % out.write())
