# The water comes back, layer 6 of 8 from the floor. Written by design/generator/tide.py.
execute positioned {{pos:anchor/quay-board}} run fill ~-14 ~-4 ~13 ~26 ~-4 ~39 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run setblock ~8 ~-4 ~27 minecraft:iron_chain[axis=y,waterlogged=true]
execute positioned {{pos:anchor/quay-board}} run fill ~6 ~-4 ~13 ~12 ~-4 ~13 minecraft:stone_brick_stairs[facing=north,half=bottom,shape=straight,waterlogged=true]
