# The water comes back, layer 4 of 8 from the floor. Written by design/generator/tide.py.
execute positioned {{pos:anchor/quay-board}} run fill ~-10 ~-6 ~15 ~24 ~-6 ~37 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run setblock ~8 ~-6 ~27 minecraft:iron_chain[axis=y,waterlogged=true]
