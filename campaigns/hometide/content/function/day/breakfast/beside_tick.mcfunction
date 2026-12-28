# breakfast/beside: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add breakfast/beside_t ht_day 1
execute if score breakfast/beside_t ht_day matches 0 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~2.35 ~0.45 ~0.25
execute if score breakfast/beside_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] -35.7 3.8
execute if score breakfast/beside_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] 47.2 3.2
execute if score breakfast/beside_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] 65.1 2.0
execute if score breakfast/beside_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] 72.8 1.4
execute if score breakfast/beside_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] 77.0 1.1
execute if score breakfast/beside_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] -119.1 2.3
execute if score breakfast/beside_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] -144.3 3.8
execute if score breakfast/beside_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] 103.0 1.1
execute if score breakfast/beside_t ht_day matches 4 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~2.35 ~0.45 ~0.25
execute if score breakfast/beside_t ht_day matches 14 run function {{own:day/breakfast/cat_in}}
execute if score breakfast/beside_t ht_day matches 15 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.35 ~1.248 ~2.05 180.0 0
execute if score breakfast/beside_t ht_day matches 16 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.35 ~1.092 ~1.6 180.0 0
execute if score breakfast/beside_t ht_day matches 17 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.35 ~0.832 ~1.15 180.0 0
execute if score breakfast/beside_t ht_day matches 18 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.35 ~0.468 ~0.7 180.0 0
execute if score breakfast/beside_t ht_day matches 19 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.35 ~ ~0.25 72.5 0
execute if score breakfast/beside_t ht_day matches 19 run execute at @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] run playsound minecraft:block.wool.fall neutral @a ~ ~ ~ 2 0.8
execute if score breakfast/beside_t ht_day matches 19 run execute at @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] run playsound minecraft:block.wool.step neutral @a ~ ~ ~ 2 0.6
execute if score breakfast/beside_t ht_day matches 19 run function {{own:day/breakfast/staring}}
execute if score breakfast/beside_t ht_day matches 19 run rotate @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] -47.9 -0.6
execute if score breakfast/beside_t ht_day matches 19 run rotate @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] 28.6 -0.8
execute if score breakfast/beside_t ht_day matches 19 run rotate @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] 56.9 -0.5
execute if score breakfast/beside_t ht_day matches 19 run rotate @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] 68.4 -0.3
execute if score breakfast/beside_t ht_day matches 19 run rotate @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] 74.1 -0.3
execute if score breakfast/beside_t ht_day matches 19 run rotate @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] -111.7 -0.4
execute if score breakfast/beside_t ht_day matches 19 run rotate @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] -127.1 -0.7
execute if score breakfast/beside_t ht_day matches 19 run rotate @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] 103.4 -0.3
execute if score breakfast/beside_t ht_day matches 38 run data modify entity @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] Sitting set value 1b
execute if score breakfast/beside_t ht_day matches 42 run function {{own:day/breakfast/click_in}}
execute if score breakfast/beside_t ht_day matches 42 run scoreboard players set kelda-clicks ht_day 0
execute if score breakfast/beside_t ht_day matches 42 run scoreboard players set kelda-rest ht_day 0
execute if score breakfast/beside_t ht_day matches 42 run scoreboard players set kelda-purr ht_day 0
execute if score breakfast/beside_t ht_day matches 42 run scoreboard players set kelda-left ht_day 400
execute if score breakfast/beside_t ht_day matches 42 run scoreboard players set kelda-listens ht_day 1
execute if score breakfast/beside_t ht_day matches 42 run function {{own:day/breakfast/listen}}
execute if score breakfast/beside_t ht_day matches ..64 run schedule function {{own:day/breakfast/beside_tick}} 1t
