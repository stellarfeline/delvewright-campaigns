# kelda/leads_0: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_0_t ht_day 1
execute if score kelda/leads_0_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_0_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_0_t ht_day matches 0 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 0b
execute if score kelda/leads_0_t ht_day matches 2 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-6.26 ~0.00 ~13.02 -154 0
execute if score kelda/leads_0_t ht_day matches 4 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-6.02 ~0.00 ~12.53 -154 0
execute if score kelda/leads_0_t ht_day matches 6 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.78 ~0.00 ~12.05 -153 0
execute if score kelda/leads_0_t ht_day matches 8 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.53 ~0.00 ~11.57 -153 0
execute if score kelda/leads_0_t ht_day matches 10 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.29 ~0.00 ~11.09 -153 0
execute if score kelda/leads_0_t ht_day matches 12 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.05 ~0.00 ~10.60 -154 0
execute if score kelda/leads_0_t ht_day matches 14 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.81 ~0.00 ~10.12 -153 0
execute if score kelda/leads_0_t ht_day matches 16 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.57 ~0.00 ~9.64 -154 0
execute if score kelda/leads_0_t ht_day matches 18 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.33 ~0.00 ~9.15 -153 0
execute if score kelda/leads_0_t ht_day matches 20 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.09 ~0.00 ~8.67 -153 0
execute if score kelda/leads_0_t ht_day matches 22 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.84 ~0.00 ~8.19 -153 0
execute if score kelda/leads_0_t ht_day matches 24 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.60 ~0.00 ~7.71 -154 0
execute if score kelda/leads_0_t ht_day matches 26 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.36 ~0.00 ~7.22 -154 0
execute if score kelda/leads_0_t ht_day matches 28 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.12 ~0.00 ~6.74 -153 0
execute if score kelda/leads_0_t ht_day matches 30 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.88 ~0.00 ~6.26 -154 0
execute if score kelda/leads_0_t ht_day matches 32 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.64 ~0.00 ~5.77 -154 0
execute if score kelda/leads_0_t ht_day matches 34 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.40 ~0.00 ~5.29 -153 0
execute if score kelda/leads_0_t ht_day matches 36 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.15 ~0.00 ~4.81 -153 0
execute if score kelda/leads_0_t ht_day matches 38 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.91 ~0.00 ~4.33 -153 0
execute if score kelda/leads_0_t ht_day matches 40 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.67 ~0.00 ~3.84 -154 0
execute if score kelda/leads_0_t ht_day matches 42 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.43 ~0.00 ~3.36 -153 0
execute if score kelda/leads_0_t ht_day matches 44 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.19 ~0.00 ~2.87 -154 0
execute if score kelda/leads_0_t ht_day matches 46 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.95 ~0.00 ~2.39 -154 0
execute if score kelda/leads_0_t ht_day matches 48 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.71 ~0.00 ~1.91 -153 0
execute if score kelda/leads_0_t ht_day matches 48 run function {{own:day/kelda/prints_0_0}}
execute if score kelda/leads_0_t ht_day matches 50 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.46 ~0.00 ~1.43 -153 0
execute if score kelda/leads_0_t ht_day matches 52 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.22 ~0.00 ~0.94 -153 0
execute if score kelda/leads_0_t ht_day matches 54 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~0.02 ~0.00 ~0.46 -154 0
execute if score kelda/leads_0_t ht_day matches 55 run function {{own:day/kelda/prints_0_1}}
execute if score kelda/leads_0_t ht_day matches 56 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~0.14 ~0.00 ~0.22 -154 0
execute if score kelda/leads_0_t ht_day matches 57 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 1b
execute if score kelda/leads_0_t ht_day matches 57 run scoreboard players set kelda-lead ht_day 1
execute if score kelda/leads_0_t ht_day matches 57 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_0_t ht_day matches 57 run scoreboard players set kelda-call ht_day 0
execute if score kelda/leads_0_t ht_day matches 57 run schedule function {{own:day/kelda/listens}} 10t
execute if score kelda/leads_0_t ht_day matches ..57 run schedule function {{own:day/kelda/leads_0_tick}} 1t
