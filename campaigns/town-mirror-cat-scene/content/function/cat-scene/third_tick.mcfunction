# third: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add third_t mcs 1
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_bernt,limit=1] -10.2 -22.2
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_elin,limit=1] 58.3 -12.3
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_kettil,limit=1] 69.7 -8.2
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_magnhild,limit=1] 75.2 -6.0
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_oskar,limit=1] 78.4 -4.8
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_runa,limit=1] -128.5 -14.4
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_vidar,limit=1] -169.8 -22.2
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_inga,limit=1] 101.6 -4.8
execute if score third_t mcs matches 0 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~9.1 ~-1 ~-2.25 90 -5
execute if score third_t mcs matches 60 run rotate @e[type=minecraft:cat,tag=mcs_cat,limit=1] 90 -20
execute if score third_t mcs matches 100 run rotate @e[type=minecraft:cat,tag=mcs_cat,limit=1] 90 6
execute if score third_t mcs matches ..175 run schedule function {{own:cat-scene/third_tick}} 1t
