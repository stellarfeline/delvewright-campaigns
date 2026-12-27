# The water comes back, layer 7 of 8 from the floor. Written by design/generator/tide.py.
execute positioned {{pos:anchor/quay-board}} run fill ~-14 ~-3 ~12 ~27 ~-3 ~40 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run setblock ~8 ~-3 ~27 minecraft:iron_chain[axis=y,waterlogged=true]
execute positioned {{pos:anchor/quay-board}} run fill ~6 ~-3 ~12 ~12 ~-3 ~12 minecraft:stone_brick_stairs[facing=north,half=bottom,shape=straight,waterlogged=true]
