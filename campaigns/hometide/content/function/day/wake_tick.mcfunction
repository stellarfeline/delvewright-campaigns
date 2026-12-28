# wake: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add wake_t ht_day 1
execute if score wake_t ht_day matches 0 run function {{own:day/seated}}
execute if score wake_t ht_day matches 0 run function {{own:day/faces/smiling}}
execute if score wake_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] -10.2 3.0
execute if score wake_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] 58.3 1.6
execute if score wake_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] 69.7 1.1
execute if score wake_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] 75.2 0.8
execute if score wake_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] 78.4 0.6
execute if score wake_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] -128.5 1.9
execute if score wake_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] -169.8 3.0
execute if score wake_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] 101.6 0.6
execute if score wake_t ht_day matches 2 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 26
execute if score wake_t ht_day matches 2 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~0.7 ~0.55 ~-1.84
execute if score wake_t ht_day matches 26 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.78 0 30
execute if score wake_t ht_day matches 26 run execute at @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.3
execute if score wake_t ht_day matches 27 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.7 0 30
execute if score wake_t ht_day matches 28 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.66 0 30
execute if score wake_t ht_day matches 29 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.74 0 30
execute if score wake_t ht_day matches 30 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.8 0 30
execute if score wake_t ht_day matches 31 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 30
execute if score wake_t ht_day matches 44 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.78 0 30
execute if score wake_t ht_day matches 44 run execute at @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.2
execute if score wake_t ht_day matches 45 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.7 0 30
execute if score wake_t ht_day matches 46 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.66 0 30
execute if score wake_t ht_day matches 47 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.74 0 30
execute if score wake_t ht_day matches 48 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.8 0 30
execute if score wake_t ht_day matches 49 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 30
execute if score wake_t ht_day matches 60 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.78 0 30
execute if score wake_t ht_day matches 60 run execute at @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.1
execute if score wake_t ht_day matches 61 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.7 0 30
execute if score wake_t ht_day matches 62 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.66 0 30
execute if score wake_t ht_day matches 63 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.74 0 30
execute if score wake_t ht_day matches 64 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.8 0 30
execute if score wake_t ht_day matches 65 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 30
execute if score wake_t ht_day matches 74 run rotate @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] -20 24
execute if score wake_t ht_day matches 156 run execute as @a at @s run playsound minecraft:block.bell.use record @s ~ ~ ~ 1.0 0.5
execute if score wake_t ht_day matches 156 run rotate @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] -1.6 1.9
execute if score wake_t ht_day matches 156 run rotate @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] 0.2 1.9
execute if score wake_t ht_day matches 156 run rotate @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] 1.2 1.9
execute if score wake_t ht_day matches 156 run rotate @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] 2.3 1.9
execute if score wake_t ht_day matches 156 run rotate @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] 3.4 1.9
execute if score wake_t ht_day matches 156 run rotate @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] -2.7 2.0
execute if score wake_t ht_day matches 156 run rotate @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] -1.6 2.0
execute if score wake_t ht_day matches 156 run rotate @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] 3.5 2.0
execute if score wake_t ht_day matches 156 run rotate @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] 0 6
execute if score wake_t ht_day matches 176 run execute as @a at @s run playsound minecraft:block.bell.use record @s ~ ~ ~ 0.8 0.5
execute if score wake_t ht_day matches ..190 run schedule function {{own:day/wake_tick}} 1t
