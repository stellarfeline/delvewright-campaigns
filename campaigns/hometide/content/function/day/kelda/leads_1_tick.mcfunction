# kelda/leads_1: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_1_t ht_day 1
execute if score kelda/leads_1_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_1_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_1_t ht_day matches 0 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 0b
execute if score kelda/leads_1_t ht_day matches 2 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-30.62 ~0.00 ~22.74 -153 0
execute if score kelda/leads_1_t ht_day matches 4 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-30.38 ~0.00 ~22.25 -154 0
execute if score kelda/leads_1_t ht_day matches 6 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-30.14 ~0.00 ~21.77 -154 0
execute if score kelda/leads_1_t ht_day matches 8 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-29.90 ~0.00 ~21.29 -152 0
execute if score kelda/leads_1_t ht_day matches 10 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-29.65 ~0.00 ~20.81 -137 0
execute if score kelda/leads_1_t ht_day matches 12 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-29.26 ~0.00 ~20.49 -113 0
execute if score kelda/leads_1_t ht_day matches 14 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-28.72 ~0.00 ~20.47 -93 0
execute if score kelda/leads_1_t ht_day matches 16 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-28.18 ~0.00 ~20.45 -93 0
execute if score kelda/leads_1_t ht_day matches 18 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-27.64 ~0.00 ~20.42 -93 0
execute if score kelda/leads_1_t ht_day matches 20 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-27.10 ~0.00 ~20.40 -93 0
execute if score kelda/leads_1_t ht_day matches 22 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-26.56 ~0.00 ~20.37 -92 0
execute if score kelda/leads_1_t ht_day matches 24 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-26.02 ~0.00 ~20.35 -92 0
execute if score kelda/leads_1_t ht_day matches 26 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-25.48 ~0.00 ~20.34 -92 0
execute if score kelda/leads_1_t ht_day matches 28 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-24.94 ~0.00 ~20.31 -93 0
execute if score kelda/leads_1_t ht_day matches 30 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-24.40 ~0.00 ~20.29 -93 0
execute if score kelda/leads_1_t ht_day matches 32 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-23.86 ~0.00 ~20.26 -93 0
execute if score kelda/leads_1_t ht_day matches 34 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-23.32 ~0.00 ~20.24 -93 0
execute if score kelda/leads_1_t ht_day matches 36 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-22.78 ~0.00 ~20.22 -92 0
execute if score kelda/leads_1_t ht_day matches 38 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-22.24 ~0.00 ~20.20 -92 0
execute if score kelda/leads_1_t ht_day matches 40 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-21.70 ~0.00 ~20.18 -92 0
execute if score kelda/leads_1_t ht_day matches 42 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-21.16 ~0.00 ~20.15 -93 0
execute if score kelda/leads_1_t ht_day matches 44 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-20.62 ~0.00 ~20.13 -93 0
execute if score kelda/leads_1_t ht_day matches 46 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-20.08 ~0.00 ~20.11 -93 0
execute if score kelda/leads_1_t ht_day matches 48 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-19.54 ~0.00 ~20.08 -92 0
execute if score kelda/leads_1_t ht_day matches 49 run function {{own:day/kelda/prints_1_0}}
execute if score kelda/leads_1_t ht_day matches 50 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-19.00 ~0.00 ~20.06 -92 0
execute if score kelda/leads_1_t ht_day matches 52 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-18.46 ~0.00 ~20.04 -92 0
execute if score kelda/leads_1_t ht_day matches 54 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-17.93 ~0.00 ~20.02 -93 0
execute if score kelda/leads_1_t ht_day matches 56 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-17.39 ~0.00 ~20.00 -93 0
execute if score kelda/leads_1_t ht_day matches 58 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-16.85 ~0.00 ~19.97 -93 0
execute if score kelda/leads_1_t ht_day matches 60 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-16.31 ~0.00 ~19.95 -92 0
execute if score kelda/leads_1_t ht_day matches 62 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-15.77 ~0.00 ~19.93 -92 0
execute if score kelda/leads_1_t ht_day matches 64 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-15.23 ~0.00 ~19.91 -92 0
execute if score kelda/leads_1_t ht_day matches 66 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-14.69 ~0.00 ~19.89 -93 0
execute if score kelda/leads_1_t ht_day matches 68 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-14.15 ~0.00 ~19.86 -93 0
execute if score kelda/leads_1_t ht_day matches 70 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-13.61 ~0.00 ~19.84 -93 0
execute if score kelda/leads_1_t ht_day matches 72 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-13.07 ~0.00 ~19.81 -93 0
execute if score kelda/leads_1_t ht_day matches 74 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-12.53 ~0.00 ~19.79 -92 0
execute if score kelda/leads_1_t ht_day matches 76 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-11.99 ~0.00 ~19.77 -92 0
execute if score kelda/leads_1_t ht_day matches 78 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-11.45 ~0.00 ~19.75 -92 0
execute if score kelda/leads_1_t ht_day matches 80 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-10.91 ~0.00 ~19.73 -93 0
execute if score kelda/leads_1_t ht_day matches 82 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-10.37 ~0.00 ~19.70 -93 0
execute if score kelda/leads_1_t ht_day matches 84 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-9.83 ~0.00 ~19.68 -93 0
execute if score kelda/leads_1_t ht_day matches 86 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-9.29 ~0.00 ~19.66 -92 0
execute if score kelda/leads_1_t ht_day matches 88 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-8.75 ~0.00 ~19.63 -92 0
execute if score kelda/leads_1_t ht_day matches 90 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-8.21 ~0.00 ~19.62 -92 0
execute if score kelda/leads_1_t ht_day matches 92 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-7.67 ~0.00 ~19.59 -92 0
execute if score kelda/leads_1_t ht_day matches 93 run function {{own:day/kelda/prints_1_1}}
execute if score kelda/leads_1_t ht_day matches 94 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-7.14 ~0.00 ~19.57 -93 0
execute if score kelda/leads_1_t ht_day matches 96 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-6.60 ~0.00 ~19.55 -93 0
execute if score kelda/leads_1_t ht_day matches 98 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-6.06 ~0.00 ~19.52 -100 0
execute if score kelda/leads_1_t ht_day matches 100 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.54 ~0.00 ~19.45 -123 0
execute if score kelda/leads_1_t ht_day matches 102 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.25 ~0.00 ~19.00 -147 0
execute if score kelda/leads_1_t ht_day matches 104 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-5.01 ~0.00 ~18.51 -153 0
execute if score kelda/leads_1_t ht_day matches 106 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.77 ~0.00 ~18.03 -154 0
execute if score kelda/leads_1_t ht_day matches 108 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.52 ~0.00 ~17.55 -154 0
execute if score kelda/leads_1_t ht_day matches 110 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.29 ~0.00 ~17.06 -153 0
execute if score kelda/leads_1_t ht_day matches 112 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-4.04 ~0.00 ~16.58 -153 0
execute if score kelda/leads_1_t ht_day matches 114 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.80 ~0.00 ~16.10 -153 0
execute if score kelda/leads_1_t ht_day matches 116 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.56 ~0.00 ~15.62 -154 0
execute if score kelda/leads_1_t ht_day matches 118 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.32 ~0.00 ~15.13 -154 0
execute if score kelda/leads_1_t ht_day matches 120 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-3.08 ~0.00 ~14.65 -154 0
execute if score kelda/leads_1_t ht_day matches 122 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.84 ~0.00 ~14.17 -154 0
execute if score kelda/leads_1_t ht_day matches 124 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.60 ~0.00 ~13.68 -153 0
execute if score kelda/leads_1_t ht_day matches 126 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.35 ~0.00 ~13.20 -153 0
execute if score kelda/leads_1_t ht_day matches 128 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-2.11 ~0.00 ~12.72 -153 0
execute if score kelda/leads_1_t ht_day matches 130 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.86 ~0.00 ~12.24 -154 0
execute if score kelda/leads_1_t ht_day matches 132 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.63 ~0.00 ~11.75 -158 0
execute if score kelda/leads_1_t ht_day matches 134 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.45 ~0.00 ~11.25 -164 0
execute if score kelda/leads_1_t ht_day matches 136 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.35 ~0.00 ~10.72 -168 0
execute if score kelda/leads_1_t ht_day matches 137 run function {{own:day/kelda/prints_1_2}}
execute if score kelda/leads_1_t ht_day matches 138 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.24 ~0.00 ~10.19 -168 0
execute if score kelda/leads_1_t ht_day matches 140 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.13 ~0.00 ~9.66 -169 0
execute if score kelda/leads_1_t ht_day matches 142 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-1.03 ~0.00 ~9.13 -169 0
execute if score kelda/leads_1_t ht_day matches 144 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.92 ~0.00 ~8.60 -169 0
execute if score kelda/leads_1_t ht_day matches 146 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.82 ~0.00 ~8.07 -168 0
execute if score kelda/leads_1_t ht_day matches 148 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.71 ~0.00 ~7.54 -168 0
execute if score kelda/leads_1_t ht_day matches 150 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.60 ~0.00 ~7.01 -170 0
execute if score kelda/leads_1_t ht_day matches 152 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.52 ~0.00 ~6.48 -175 0
execute if score kelda/leads_1_t ht_day matches 154 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~5.94 -179 0
execute if score kelda/leads_1_t ht_day matches 156 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~5.40 -180 0
execute if score kelda/leads_1_t ht_day matches 158 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~4.86 -180 0
execute if score kelda/leads_1_t ht_day matches 160 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~4.32 -180 0
execute if score kelda/leads_1_t ht_day matches 162 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~3.78 -180 0
execute if score kelda/leads_1_t ht_day matches 164 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~3.24 -180 0
execute if score kelda/leads_1_t ht_day matches 166 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~2.70 -180 0
execute if score kelda/leads_1_t ht_day matches 168 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~2.16 -180 0
execute if score kelda/leads_1_t ht_day matches 170 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~1.62 -180 0
execute if score kelda/leads_1_t ht_day matches 172 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~1.08 -180 0
execute if score kelda/leads_1_t ht_day matches 174 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~0.54 -180 0
execute if score kelda/leads_1_t ht_day matches 175 run function {{own:day/kelda/prints_1_3}}
execute if score kelda/leads_1_t ht_day matches 176 run execute positioned {{pos:anchor/castle-gate}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-0.50 ~0.00 ~0.38 -180 0
execute if score kelda/leads_1_t ht_day matches 177 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 1b
execute if score kelda/leads_1_t ht_day matches 177 run scoreboard players set kelda-lead ht_day 2
execute if score kelda/leads_1_t ht_day matches 177 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_1_t ht_day matches 177 run scoreboard players set kelda-call ht_day 0
execute if score kelda/leads_1_t ht_day matches 177 run schedule function {{own:day/kelda/listens}} 10t
execute if score kelda/leads_1_t ht_day matches ..177 run schedule function {{own:day/kelda/leads_1_tick}} 1t
