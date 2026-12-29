# kelda/leads_1: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_1_t ht_day 1
execute if score kelda/leads_1_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_1_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_1_t ht_day matches 0 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 0b
execute if score kelda/leads_1_t ht_day matches 2 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-31.12 ~0.00 ~22.24 -153 0
execute if score kelda/leads_1_t ht_day matches 4 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-30.88 ~0.00 ~21.75 -154 0
execute if score kelda/leads_1_t ht_day matches 6 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-30.64 ~0.00 ~21.27 -154 0
execute if score kelda/leads_1_t ht_day matches 8 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-30.40 ~0.00 ~20.79 -152 0
execute if score kelda/leads_1_t ht_day matches 10 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-30.15 ~0.00 ~20.31 -137 0
execute if score kelda/leads_1_t ht_day matches 12 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-29.76 ~0.00 ~19.99 -113 0
execute if score kelda/leads_1_t ht_day matches 14 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-29.22 ~0.00 ~19.97 -93 0
execute if score kelda/leads_1_t ht_day matches 16 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-28.68 ~0.00 ~19.95 -93 0
execute if score kelda/leads_1_t ht_day matches 18 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-28.14 ~0.00 ~19.92 -93 0
execute if score kelda/leads_1_t ht_day matches 20 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-27.60 ~0.00 ~19.90 -93 0
execute if score kelda/leads_1_t ht_day matches 22 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-27.06 ~0.00 ~19.87 -92 0
execute if score kelda/leads_1_t ht_day matches 24 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-26.52 ~0.00 ~19.85 -92 0
execute if score kelda/leads_1_t ht_day matches 26 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-25.98 ~0.00 ~19.84 -92 0
execute if score kelda/leads_1_t ht_day matches 28 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-25.44 ~0.00 ~19.81 -93 0
execute if score kelda/leads_1_t ht_day matches 30 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-24.90 ~0.00 ~19.79 -93 0
execute if score kelda/leads_1_t ht_day matches 32 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-24.36 ~0.00 ~19.76 -93 0
execute if score kelda/leads_1_t ht_day matches 34 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-23.82 ~0.00 ~19.74 -93 0
execute if score kelda/leads_1_t ht_day matches 36 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-23.28 ~0.00 ~19.72 -92 0
execute if score kelda/leads_1_t ht_day matches 38 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-22.74 ~0.00 ~19.70 -92 0
execute if score kelda/leads_1_t ht_day matches 40 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-22.20 ~0.00 ~19.68 -92 0
execute if score kelda/leads_1_t ht_day matches 42 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-21.66 ~0.00 ~19.65 -93 0
execute if score kelda/leads_1_t ht_day matches 44 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-21.12 ~0.00 ~19.63 -93 0
execute if score kelda/leads_1_t ht_day matches 46 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-20.58 ~0.00 ~19.61 -93 0
execute if score kelda/leads_1_t ht_day matches 48 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-20.04 ~0.00 ~19.58 -92 0
execute if score kelda/leads_1_t ht_day matches 49 run function {{own:day/kelda/prints_1_0}}
execute if score kelda/leads_1_t ht_day matches 50 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-19.50 ~0.00 ~19.56 -92 0
execute if score kelda/leads_1_t ht_day matches 52 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-18.96 ~0.00 ~19.54 -92 0
execute if score kelda/leads_1_t ht_day matches 54 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-18.43 ~0.00 ~19.52 -93 0
execute if score kelda/leads_1_t ht_day matches 56 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-17.89 ~0.00 ~19.50 -93 0
execute if score kelda/leads_1_t ht_day matches 58 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-17.35 ~0.00 ~19.47 -93 0
execute if score kelda/leads_1_t ht_day matches 60 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-16.81 ~0.00 ~19.45 -92 0
execute if score kelda/leads_1_t ht_day matches 62 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-16.27 ~0.00 ~19.43 -92 0
execute if score kelda/leads_1_t ht_day matches 64 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-15.73 ~0.00 ~19.41 -92 0
execute if score kelda/leads_1_t ht_day matches 66 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-15.19 ~0.00 ~19.39 -93 0
execute if score kelda/leads_1_t ht_day matches 68 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-14.65 ~0.00 ~19.36 -93 0
execute if score kelda/leads_1_t ht_day matches 70 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-14.11 ~0.00 ~19.34 -93 0
execute if score kelda/leads_1_t ht_day matches 72 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-13.57 ~0.00 ~19.31 -93 0
execute if score kelda/leads_1_t ht_day matches 74 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-13.03 ~0.00 ~19.29 -92 0
execute if score kelda/leads_1_t ht_day matches 76 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-12.49 ~0.00 ~19.27 -92 0
execute if score kelda/leads_1_t ht_day matches 78 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-11.95 ~0.00 ~19.25 -92 0
execute if score kelda/leads_1_t ht_day matches 80 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-11.41 ~0.00 ~19.23 -93 0
execute if score kelda/leads_1_t ht_day matches 82 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-10.87 ~0.00 ~19.20 -93 0
execute if score kelda/leads_1_t ht_day matches 84 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-10.33 ~0.00 ~19.18 -93 0
execute if score kelda/leads_1_t ht_day matches 86 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-9.79 ~0.00 ~19.16 -92 0
execute if score kelda/leads_1_t ht_day matches 88 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-9.25 ~0.00 ~19.13 -92 0
execute if score kelda/leads_1_t ht_day matches 90 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-8.71 ~0.00 ~19.12 -92 0
execute if score kelda/leads_1_t ht_day matches 92 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-8.17 ~0.00 ~19.09 -92 0
execute if score kelda/leads_1_t ht_day matches 93 run function {{own:day/kelda/prints_1_1}}
execute if score kelda/leads_1_t ht_day matches 94 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-7.64 ~0.00 ~19.07 -93 0
execute if score kelda/leads_1_t ht_day matches 96 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-7.10 ~0.00 ~19.05 -93 0
execute if score kelda/leads_1_t ht_day matches 98 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-6.56 ~0.00 ~19.02 -100 0
execute if score kelda/leads_1_t ht_day matches 100 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-6.04 ~0.00 ~18.95 -123 0
execute if score kelda/leads_1_t ht_day matches 102 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.75 ~0.00 ~18.50 -147 0
execute if score kelda/leads_1_t ht_day matches 104 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.51 ~0.00 ~18.01 -153 0
execute if score kelda/leads_1_t ht_day matches 106 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.27 ~0.00 ~17.53 -154 0
execute if score kelda/leads_1_t ht_day matches 108 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.02 ~0.00 ~17.05 -154 0
execute if score kelda/leads_1_t ht_day matches 110 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.79 ~0.00 ~16.56 -153 0
execute if score kelda/leads_1_t ht_day matches 112 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.54 ~0.00 ~16.08 -153 0
execute if score kelda/leads_1_t ht_day matches 114 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.30 ~0.00 ~15.60 -153 0
execute if score kelda/leads_1_t ht_day matches 116 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.06 ~0.00 ~15.12 -154 0
execute if score kelda/leads_1_t ht_day matches 118 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.82 ~0.00 ~14.63 -154 0
execute if score kelda/leads_1_t ht_day matches 120 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.58 ~0.00 ~14.15 -154 0
execute if score kelda/leads_1_t ht_day matches 122 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.34 ~0.00 ~13.67 -154 0
execute if score kelda/leads_1_t ht_day matches 124 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.10 ~0.00 ~13.18 -153 0
execute if score kelda/leads_1_t ht_day matches 126 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.85 ~0.00 ~12.70 -153 0
execute if score kelda/leads_1_t ht_day matches 128 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.61 ~0.00 ~12.22 -153 0
execute if score kelda/leads_1_t ht_day matches 130 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.36 ~0.00 ~11.74 -154 0
execute if score kelda/leads_1_t ht_day matches 132 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.13 ~0.00 ~11.25 -158 0
execute if score kelda/leads_1_t ht_day matches 134 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.95 ~0.00 ~10.75 -164 0
execute if score kelda/leads_1_t ht_day matches 136 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.85 ~0.00 ~10.22 -168 0
execute if score kelda/leads_1_t ht_day matches 137 run function {{own:day/kelda/prints_1_2}}
execute if score kelda/leads_1_t ht_day matches 138 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.74 ~0.00 ~9.69 -168 0
execute if score kelda/leads_1_t ht_day matches 140 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.63 ~0.00 ~9.16 -169 0
execute if score kelda/leads_1_t ht_day matches 142 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.53 ~0.00 ~8.63 -169 0
execute if score kelda/leads_1_t ht_day matches 144 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.42 ~0.00 ~8.10 -169 0
execute if score kelda/leads_1_t ht_day matches 146 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.32 ~0.00 ~7.57 -168 0
execute if score kelda/leads_1_t ht_day matches 148 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.21 ~0.00 ~7.04 -168 0
execute if score kelda/leads_1_t ht_day matches 150 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.10 ~0.00 ~6.51 -170 0
execute if score kelda/leads_1_t ht_day matches 152 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.02 ~0.00 ~5.98 -175 0
execute if score kelda/leads_1_t ht_day matches 154 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~5.44 -179 0
execute if score kelda/leads_1_t ht_day matches 156 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~4.90 -180 0
execute if score kelda/leads_1_t ht_day matches 158 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~4.36 -180 0
execute if score kelda/leads_1_t ht_day matches 160 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~3.82 -180 0
execute if score kelda/leads_1_t ht_day matches 162 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~3.28 -180 0
execute if score kelda/leads_1_t ht_day matches 164 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~2.74 -180 0
execute if score kelda/leads_1_t ht_day matches 166 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~2.20 -180 0
execute if score kelda/leads_1_t ht_day matches 168 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~1.66 -180 0
execute if score kelda/leads_1_t ht_day matches 170 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~1.12 -180 0
execute if score kelda/leads_1_t ht_day matches 172 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~0.58 -180 0
execute if score kelda/leads_1_t ht_day matches 174 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~0.04 -180 0
execute if score kelda/leads_1_t ht_day matches 175 run function {{own:day/kelda/prints_1_3}}
execute if score kelda/leads_1_t ht_day matches 176 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.00 ~0.00 ~-0.12 -180 0
execute if score kelda/leads_1_t ht_day matches 177 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 1b
execute if score kelda/leads_1_t ht_day matches 177 run scoreboard players set kelda-lead ht_day 2
execute if score kelda/leads_1_t ht_day matches 177 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_1_t ht_day matches 177 run scoreboard players set kelda-call ht_day 0
execute if score kelda/leads_1_t ht_day matches 177 run schedule function {{own:day/kelda/listens}} 10t
execute if score kelda/leads_1_t ht_day matches ..177 run schedule function {{own:day/kelda/leads_1_tick}} 1t
