# served_whole: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add served_whole_t ht_day 1
execute if score served_whole_t ht_day matches 0 run function {{own:day/seated}}
execute if score served_whole_t ht_day matches 0 run function {{own:day/faces/smiling}}
execute if score served_whole_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] -10.2 3.0
execute if score served_whole_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] 58.3 1.6
execute if score served_whole_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] 69.7 1.1
execute if score served_whole_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] 75.2 0.8
execute if score served_whole_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] 78.4 0.6
execute if score served_whole_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] -128.5 1.9
execute if score served_whole_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] -169.8 3.0
execute if score served_whole_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] 101.6 0.6
execute if score served_whole_t ht_day matches 2 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 26
execute if score served_whole_t ht_day matches 30 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.78 0 30
execute if score served_whole_t ht_day matches 30 run execute at @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.2
execute if score served_whole_t ht_day matches 31 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.7 0 30
execute if score served_whole_t ht_day matches 32 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.66 0 30
execute if score served_whole_t ht_day matches 33 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.74 0 30
execute if score served_whole_t ht_day matches 34 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.8 0 30
execute if score served_whole_t ht_day matches 35 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 30
execute if score served_whole_t ht_day matches 48 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.78 0 30
execute if score served_whole_t ht_day matches 48 run execute at @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.2
execute if score served_whole_t ht_day matches 49 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.7 0 30
execute if score served_whole_t ht_day matches 50 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.66 0 30
execute if score served_whole_t ht_day matches 51 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.74 0 30
execute if score served_whole_t ht_day matches 52 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.8 0 30
execute if score served_whole_t ht_day matches 53 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 30
execute if score served_whole_t ht_day matches 66 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.78 0 30
execute if score served_whole_t ht_day matches 66 run execute at @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.2
execute if score served_whole_t ht_day matches 67 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.7 0 30
execute if score served_whole_t ht_day matches 68 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.66 0 30
execute if score served_whole_t ht_day matches 69 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.74 0 30
execute if score served_whole_t ht_day matches 70 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.8 0 30
execute if score served_whole_t ht_day matches 71 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 30
execute if score served_whole_t ht_day matches 115 run rotate @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] -81.5 -19.6
execute if score served_whole_t ht_day matches 115 run rotate @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] -78.4 -25.8
execute if score served_whole_t ht_day matches 115 run rotate @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] -75.2 -31.5
execute if score served_whole_t ht_day matches 115 run rotate @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] -69.7 -39.7
execute if score served_whole_t ht_day matches 115 run rotate @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] -58.3 -51.5
execute if score served_whole_t ht_day matches 115 run rotate @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] -97.4 -17.1
execute if score served_whole_t ht_day matches 115 run rotate @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] -98.5 -19.6
execute if score served_whole_t ht_day matches 115 run rotate @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] -121.7 -51.5
execute if score served_whole_t ht_day matches 203 run function {{own:day/strike}}
execute if score served_whole_t ht_day matches ..203 run schedule function {{own:day/served_whole_tick}} 1t
