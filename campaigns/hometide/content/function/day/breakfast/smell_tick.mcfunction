# breakfast/smell: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add breakfast/smell_t ht_day 1
execute if score breakfast/smell_t ht_day matches 0 run function {{own:day/breakfast/deaf}}
execute if score breakfast/smell_t ht_day matches 0 run data modify entity @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] Sitting set value 0b
execute if score breakfast/smell_t ht_day matches 3 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.3 ~ ~0.237 104.6 0.0
execute if score breakfast/smell_t ht_day matches 3 run execute at @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] run playsound minecraft:block.wool.step neutral @a ~ ~ ~ 0.5 1.4
execute if score breakfast/smell_t ht_day matches 4 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.25 ~ ~0.224 104.6 0.0
execute if score breakfast/smell_t ht_day matches 4 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~2.267 ~0.495 ~0.228
execute if score breakfast/smell_t ht_day matches 5 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.2 ~ ~0.211 104.6 0.0
execute if score breakfast/smell_t ht_day matches 5 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~2.183 ~0.54 ~0.207
execute if score breakfast/smell_t ht_day matches 6 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.15 ~ ~0.198 104.6 0.0
execute if score breakfast/smell_t ht_day matches 6 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~2.1 ~0.585 ~0.185
execute if score breakfast/smell_t ht_day matches 7 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.1 ~ ~0.185 104.6 0.0
execute if score breakfast/smell_t ht_day matches 7 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~2.017 ~0.63 ~0.163
execute if score breakfast/smell_t ht_day matches 8 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.05 ~ ~0.172 104.6 0.0
execute if score breakfast/smell_t ht_day matches 8 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~1.933 ~0.675 ~0.142
execute if score breakfast/smell_t ht_day matches 9 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2 ~ ~0.159 104.6 0.0
execute if score breakfast/smell_t ht_day matches 9 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~1.85 ~0.72 ~0.12
execute if score breakfast/smell_t ht_day matches 10 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.95 ~ ~0.146 104.6 0.0
execute if score breakfast/smell_t ht_day matches 10 run execute at @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] run playsound minecraft:block.wool.step neutral @a ~ ~ ~ 0.5 1.4
execute if score breakfast/smell_t ht_day matches 11 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.9 ~ ~0.133 104.6 0.0
execute if score breakfast/smell_t ht_day matches 12 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 0.0
execute if score breakfast/smell_t ht_day matches 13 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 2.5
execute if score breakfast/smell_t ht_day matches 14 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 5.0
execute if score breakfast/smell_t ht_day matches 15 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 7.5
execute if score breakfast/smell_t ht_day matches 16 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 10.0
execute if score breakfast/smell_t ht_day matches 16 run execute at @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] run playsound minecraft:entity.fox.sniff neutral @a ~ ~ ~ 1.0 1.35
execute if score breakfast/smell_t ht_day matches 17 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 15.0
execute if score breakfast/smell_t ht_day matches 18 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 20.0
execute if score breakfast/smell_t ht_day matches 19 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 16.7
execute if score breakfast/smell_t ht_day matches 20 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 13.3
execute if score breakfast/smell_t ht_day matches 21 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 10.0
execute if score breakfast/smell_t ht_day matches 24 run execute at @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] run playsound minecraft:entity.fox.sniff neutral @a ~ ~ ~ 1.0 1.35
execute if score breakfast/smell_t ht_day matches 25 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 15.0
execute if score breakfast/smell_t ht_day matches 26 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 20.0
execute if score breakfast/smell_t ht_day matches 27 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 16.7
execute if score breakfast/smell_t ht_day matches 28 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 13.3
execute if score breakfast/smell_t ht_day matches 29 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 10.0
execute if score breakfast/smell_t ht_day matches 32 run execute at @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] run playsound minecraft:entity.fox.sniff neutral @a ~ ~ ~ 1.0 1.35
execute if score breakfast/smell_t ht_day matches 33 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 15.0
execute if score breakfast/smell_t ht_day matches 34 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 20.0
execute if score breakfast/smell_t ht_day matches 35 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 16.7
execute if score breakfast/smell_t ht_day matches 36 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 13.3
execute if score breakfast/smell_t ht_day matches 37 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.85 ~ ~0.12 104.6 10.0
execute if score breakfast/smell_t ht_day matches 41 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~1.933 ~0.675 ~0.142
execute if score breakfast/smell_t ht_day matches 41 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.92 ~ ~0.146 -69.6 0.0
execute if score breakfast/smell_t ht_day matches 41 run execute at @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] run playsound minecraft:block.wool.step neutral @a ~ ~ ~ 0.5 1.4
execute if score breakfast/smell_t ht_day matches 42 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~2.017 ~0.63 ~0.163
execute if score breakfast/smell_t ht_day matches 42 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~1.99 ~ ~0.172 -69.6 0.0
execute if score breakfast/smell_t ht_day matches 43 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~2.1 ~0.585 ~0.185
execute if score breakfast/smell_t ht_day matches 43 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.06 ~ ~0.198 -69.6 0.0
execute if score breakfast/smell_t ht_day matches 44 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~2.183 ~0.54 ~0.207
execute if score breakfast/smell_t ht_day matches 44 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.13 ~ ~0.224 -69.6 0.0
execute if score breakfast/smell_t ht_day matches 45 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~2.267 ~0.495 ~0.228
execute if score breakfast/smell_t ht_day matches 45 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.2 ~ ~0.25 -69.6 0.0
execute if score breakfast/smell_t ht_day matches 46 run execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~2.35 ~0.45 ~0.25
execute if score breakfast/smell_t ht_day matches 46 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.2 ~ ~0.25 -34.1 0.0
execute if score breakfast/smell_t ht_day matches 47 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.2 ~ ~0.25 1.4 0.0
execute if score breakfast/smell_t ht_day matches 48 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.2 ~ ~0.25 37.0 0.0
execute if score breakfast/smell_t ht_day matches 49 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~2.2 ~ ~0.25 72.5 0.0
execute if score breakfast/smell_t ht_day matches 49 run data modify entity @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] Sitting set value 1b
execute if score breakfast/smell_t ht_day matches ..70 run schedule function {{own:day/breakfast/smell_tick}} 1t
