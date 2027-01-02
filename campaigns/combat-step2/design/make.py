"""Writes the whole campaign from the two files of numbers: python3 design/make.py"""
import place  # noqa: F401  (first: it says where the shared parts are)

import out
import bridge
import documents
import fight
import knight
import knight_numbers
import level
import look
import mail

knight.WORDS = {"name": "马上骑士  The Mounted Knight", "down": "骑士倒下了。在火边休息，他会再来。  The knight is down. Rest at the fire and he rides again.",
                "open": "失衡  OFF BALANCE", "balance": "架势  Balance"}
out.clear()
bridge.join()
knight.write(ground=64)
fight.write()
bridge.after()
level.write()
his = knight.put(ground=64)
mine = out.write()
look.pack()
level.pack()
documents.documents(knight_numbers, mail.paint())
out.dump(("..", "minecraft", "tags", "damage_type", "bypasses_cooldown.json"), {"values": [out.NAME + ":blow"]})
out.dump(("..", "minecraft", "tags", "damage_type", "no_knockback.json"), {"values": [out.NAME + ":blow"]})
print("the knight: %d functions, %d lines; the fighter: %d functions, %d lines" % (*his, *mine))
