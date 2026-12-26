# third: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add third_t mcs 1
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_bernt,limit=1] -42.0 -17.1
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_elin,limit=1] 63.2 -10.6
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_kettil,limit=1] 73.7 -6.6
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_magnhild,limit=1] -138.0 -17.1
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_oskar,limit=1] 151.7 -20.0
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_runa,limit=1] 116.8 -10.6
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_vidar,limit=1] 106.3 -6.6
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_inga,limit=1] 101.6 -4.8
execute if score third_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] 90 0
execute if score third_t mcs matches 0 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~10.8 ~-1 ~-2.2 90 -5
execute if score third_t mcs matches 60 run rotate @e[type=minecraft:cat,tag=mcs_cat,limit=1] 90 -20
execute if score third_t mcs matches 100 run rotate @e[type=minecraft:cat,tag=mcs_cat,limit=1] 90 6
execute if score third_t mcs matches ..175 run schedule function {{own:third_tick}} 1t
