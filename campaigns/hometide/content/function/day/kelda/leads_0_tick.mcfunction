# kelda/leads_0: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_0_t ht_day 1
execute if score kelda/leads_0_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_0_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_0_t ht_day matches 0 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 0b
execute if score kelda/leads_0_t ht_day matches 2 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-6.76 ~0.00 ~12.52 -154 0
execute if score kelda/leads_0_t ht_day matches 4 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-6.52 ~0.00 ~12.03 -154 0
execute if score kelda/leads_0_t ht_day matches 6 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-6.28 ~0.00 ~11.55 -153 0
execute if score kelda/leads_0_t ht_day matches 8 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-6.03 ~0.00 ~11.07 -153 0
execute if score kelda/leads_0_t ht_day matches 10 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.79 ~0.00 ~10.59 -153 0
execute if score kelda/leads_0_t ht_day matches 12 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.55 ~0.00 ~10.10 -154 0
execute if score kelda/leads_0_t ht_day matches 14 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.31 ~0.00 ~9.62 -153 0
execute if score kelda/leads_0_t ht_day matches 16 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.07 ~0.00 ~9.14 -154 0
execute if score kelda/leads_0_t ht_day matches 18 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.83 ~0.00 ~8.65 -153 0
execute if score kelda/leads_0_t ht_day matches 20 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.59 ~0.00 ~8.17 -153 0
execute if score kelda/leads_0_t ht_day matches 22 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.34 ~0.00 ~7.69 -153 0
execute if score kelda/leads_0_t ht_day matches 24 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.10 ~0.00 ~7.21 -154 0
execute if score kelda/leads_0_t ht_day matches 26 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.86 ~0.00 ~6.72 -154 0
execute if score kelda/leads_0_t ht_day matches 28 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.62 ~0.00 ~6.24 -153 0
execute if score kelda/leads_0_t ht_day matches 30 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.38 ~0.00 ~5.76 -154 0
execute if score kelda/leads_0_t ht_day matches 32 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.14 ~0.00 ~5.27 -154 0
execute if score kelda/leads_0_t ht_day matches 34 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.90 ~0.00 ~4.79 -153 0
execute if score kelda/leads_0_t ht_day matches 36 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.65 ~0.00 ~4.31 -153 0
execute if score kelda/leads_0_t ht_day matches 38 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.41 ~0.00 ~3.83 -153 0
execute if score kelda/leads_0_t ht_day matches 40 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.17 ~0.00 ~3.34 -154 0
execute if score kelda/leads_0_t ht_day matches 42 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.93 ~0.00 ~2.86 -153 0
execute if score kelda/leads_0_t ht_day matches 44 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.69 ~0.00 ~2.37 -154 0
execute if score kelda/leads_0_t ht_day matches 46 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.45 ~0.00 ~1.89 -154 0
execute if score kelda/leads_0_t ht_day matches 48 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.21 ~0.00 ~1.41 -153 0
execute if score kelda/leads_0_t ht_day matches 48 run function {{own:day/kelda/prints_0_0}}
execute if score kelda/leads_0_t ht_day matches 50 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.96 ~0.00 ~0.93 -153 0
execute if score kelda/leads_0_t ht_day matches 52 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.72 ~0.00 ~0.44 -153 0
execute if score kelda/leads_0_t ht_day matches 54 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.48 ~0.00 ~-0.04 -154 0
execute if score kelda/leads_0_t ht_day matches 55 run function {{own:day/kelda/prints_0_1}}
execute if score kelda/leads_0_t ht_day matches 56 run execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.36 ~0.00 ~-0.28 -154 0
execute if score kelda/leads_0_t ht_day matches 57 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 1b
execute if score kelda/leads_0_t ht_day matches 57 run scoreboard players set kelda-lead ht_day 1
execute if score kelda/leads_0_t ht_day matches 57 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_0_t ht_day matches 57 run scoreboard players set kelda-call ht_day 0
execute if score kelda/leads_0_t ht_day matches 57 run schedule function {{own:day/kelda/listens}} 10t
execute if score kelda/leads_0_t ht_day matches ..57 run schedule function {{own:day/kelda/leads_0_tick}} 1t
