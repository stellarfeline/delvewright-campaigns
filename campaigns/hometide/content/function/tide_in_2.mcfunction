# The water comes back, layer 2 of 8 from the floor. Written by design/generator/tide.py.
execute positioned {{pos:anchor/quay-board}} run fill ~-8 ~-8 ~20 ~21 ~-8 ~26 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run fill ~-8 ~-8 ~27 ~9 ~-8 ~27 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run fill ~11 ~-8 ~27 ~21 ~-8 ~27 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run fill ~-8 ~-8 ~28 ~21 ~-8 ~35 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run setblock ~8 ~-8 ~27 minecraft:iron_chain[axis=y,waterlogged=true]
