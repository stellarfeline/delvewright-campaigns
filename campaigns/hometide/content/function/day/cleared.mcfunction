# The settings round the party's places are gone: it is laid there itself.
execute positioned {{pos:anchor/table}} run setblock ~-1 ~ ~-1 minecraft:air
execute positioned {{pos:anchor/table}} run setblock ~-1 ~ ~1 minecraft:air
execute positioned {{pos:anchor/table}} run setblock ~ ~ ~-1 minecraft:air
execute positioned {{pos:anchor/table}} run setblock ~ ~ ~1 minecraft:air
execute positioned {{pos:anchor/table}} run setblock ~1 ~ ~-1 minecraft:air
execute positioned {{pos:anchor/table}} run setblock ~1 ~ ~1 minecraft:air
# The table lamp's light, low enough to see a face by.
execute positioned {{pos:anchor/table}} run setblock ~ ~2 ~-1 minecraft:light[level=15,waterlogged=false]
