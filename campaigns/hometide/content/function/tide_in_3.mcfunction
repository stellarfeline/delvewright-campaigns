# The water comes back, layer 3 of 8 from the floor. Written by design/generator/tide.py.
execute positioned {{pos:anchor/quay-board}} run fill ~-9 ~-7 ~17 ~22 ~-7 ~19 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run fill ~-9 ~-7 ~20 ~8 ~-7 ~20 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run fill ~10 ~-7 ~20 ~22 ~-7 ~20 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run fill ~-9 ~-7 ~21 ~22 ~-7 ~36 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run setblock ~8 ~-7 ~27 minecraft:iron_chain[axis=y,waterlogged=true]
