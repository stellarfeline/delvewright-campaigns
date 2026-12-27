# breakfast/third: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add breakfast/third_t ht_day 1
execute if score breakfast/third_t ht_day matches 109 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 56.6 -0.6
execute if score breakfast/third_t ht_day matches 110 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 41.1 -1.1
execute if score breakfast/third_t ht_day matches 111 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 25.7 -1.7
execute if score breakfast/third_t ht_day matches 112 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 10.3 -2.3
execute if score breakfast/third_t ht_day matches 113 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 -5.1 -2.9
execute if score breakfast/third_t ht_day matches 114 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 -20.6 -3.4
execute if score breakfast/third_t ht_day matches 115 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 -36.0 -4.0
execute if score breakfast/third_t ht_day matches 177 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 -11.7 -2.7
execute if score breakfast/third_t ht_day matches 178 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 12.7 -1.3
execute if score breakfast/third_t ht_day matches 179 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 37.0 0.0
execute if score breakfast/third_t ht_day matches 180 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 61.3 1.3
execute if score breakfast/third_t ht_day matches 181 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 85.7 2.7
execute if score breakfast/third_t ht_day matches 182 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~1.12 110.0 4.0
execute if score breakfast/third_t ht_day matches ..190 run schedule function {{own:day/breakfast/third_tick}} 1t
