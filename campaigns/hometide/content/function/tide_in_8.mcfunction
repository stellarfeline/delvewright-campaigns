# The water comes back, layer 8 of 8 from the floor. Written by design/generator/tide.py.
execute positioned {{pos:anchor/quay-board}} run fill ~-18 ~-2 ~11 ~29 ~-2 ~41 minecraft:water replace minecraft:air
execute positioned {{pos:anchor/quay-board}} run setblock ~25 ~-2 ~19 minecraft:sea_pickle[pickles=3,waterlogged=true]
execute positioned {{pos:anchor/quay-board}} run fill ~23 ~-2 ~16 ~24 ~-2 ~16 minecraft:sea_pickle[pickles=4,waterlogged=true]
execute positioned {{pos:anchor/quay-board}} run fill ~6 ~-2 ~11 ~12 ~-2 ~11 minecraft:stone_brick_stairs[facing=north,half=bottom,shape=straight,waterlogged=true]
