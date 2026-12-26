# smell: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add smell_t mcs 1
execute if score smell_t mcs matches 0 run kill @e[type=minecraft:interaction,tag=mcs_click]
execute if score smell_t mcs matches 0 run data modify entity @e[type=minecraft:cat,tag=mcs_cat,limit=1] Sitting set value 0b
execute if score smell_t mcs matches 3 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.93 -180.0 0.0
execute if score smell_t mcs matches 4 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.86 -180.0 0.0
execute if score smell_t mcs matches 5 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.79 -180.0 0.0
execute if score smell_t mcs matches 6 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 0.0
execute if score smell_t mcs matches 7 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 3.5
execute if score smell_t mcs matches 8 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 7.0
execute if score smell_t mcs matches 9 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 10.5
execute if score smell_t mcs matches 10 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 14.0
execute if score smell_t mcs matches 10 run execute at @e[type=minecraft:cat,tag=mcs_cat,limit=1] run playsound minecraft:entity.fox.sniff neutral @a ~ ~ ~ 1.0 1.35
execute if score smell_t mcs matches 11 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 19.0
execute if score smell_t mcs matches 12 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 24.0
execute if score smell_t mcs matches 13 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 20.7
execute if score smell_t mcs matches 14 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 17.3
execute if score smell_t mcs matches 15 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 14.0
execute if score smell_t mcs matches 18 run execute at @e[type=minecraft:cat,tag=mcs_cat,limit=1] run playsound minecraft:entity.fox.sniff neutral @a ~ ~ ~ 1.0 1.35
execute if score smell_t mcs matches 19 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 19.0
execute if score smell_t mcs matches 20 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 24.0
execute if score smell_t mcs matches 21 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 20.7
execute if score smell_t mcs matches 22 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 17.3
execute if score smell_t mcs matches 23 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 14.0
execute if score smell_t mcs matches 26 run execute at @e[type=minecraft:cat,tag=mcs_cat,limit=1] run playsound minecraft:entity.fox.sniff neutral @a ~ ~ ~ 1.0 1.35
execute if score smell_t mcs matches 27 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 19.0
execute if score smell_t mcs matches 28 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 24.0
execute if score smell_t mcs matches 29 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 20.7
execute if score smell_t mcs matches 30 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 17.3
execute if score smell_t mcs matches 31 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.72 -180.0 14.0
execute if score smell_t mcs matches 35 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.82 -0.0 0.0
execute if score smell_t mcs matches 35 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~0.82 180.0 0.0
execute if score smell_t mcs matches 35 run data modify entity @e[type=minecraft:cat,tag=mcs_cat,limit=1] Sitting set value 1b
execute if score smell_t mcs matches ..70 run schedule function {{own:smell_tick}} 1t
