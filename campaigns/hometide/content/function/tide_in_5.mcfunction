# The water comes back, layer 5 of 8 from the floor. Written by design/generator/tide.py.
execute positioned {{pos:anchor/quay-board}} run fill ~-12 ~-5 ~13 ~25 ~-5 ~38 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run setblock ~8 ~-5 ~27 minecraft:iron_chain[axis=y,waterlogged=true]
execute positioned {{pos:anchor/quay-board}} run fill ~6 ~-5 ~14 ~12 ~-5 ~14 minecraft:stone_brick_stairs[facing=north,half=bottom,shape=straight,waterlogged=true]
