# kelda/leads_4: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_4_t ht_day 1
execute if score kelda/leads_4_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_4_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_4_t ht_day matches 0 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 0b
execute if score kelda/leads_4_t ht_day matches 2 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.63 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 4 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.09 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 6 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.55 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 8 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.01 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 10 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~58.47 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 12 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~57.93 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 14 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~57.39 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 16 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~56.85 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 18 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~56.31 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 20 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~55.77 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 22 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~55.23 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 24 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~54.69 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 26 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~54.15 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 28 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~53.61 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 30 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~53.07 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 32 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~52.53 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 34 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~51.99 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 36 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~51.45 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 38 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~50.91 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 40 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~50.37 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 42 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~49.83 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 44 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~49.29 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 46 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~48.75 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 48 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~48.21 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 49 run function {{own:day/kelda/prints_4_0}}
execute if score kelda/leads_4_t ht_day matches 50 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~47.67 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 52 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~47.13 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 54 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~46.59 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 56 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~46.05 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 58 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~45.51 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 60 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~44.97 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 62 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~44.43 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 64 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~43.89 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 66 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~43.35 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 68 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~42.81 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 70 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~42.27 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 72 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~41.73 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 74 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~41.19 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 76 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~40.65 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 78 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~40.11 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 80 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~39.57 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 82 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~39.03 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 84 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~38.49 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 86 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~37.95 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 88 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~37.41 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 90 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~36.87 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 92 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~36.33 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 93 run function {{own:day/kelda/prints_4_1}}
execute if score kelda/leads_4_t ht_day matches 94 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~35.79 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 96 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~35.25 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 98 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~34.71 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 100 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~34.17 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 102 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~33.63 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 104 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~33.09 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 106 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~32.55 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 108 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~32.01 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 110 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~31.47 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 112 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~30.93 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 114 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~30.39 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 116 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~29.85 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 118 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~29.31 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 120 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~28.77 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 122 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~28.23 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 124 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~27.69 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 126 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~27.15 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 128 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~26.61 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 130 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~26.07 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 132 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~25.53 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 134 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~24.99 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 136 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~24.45 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 138 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~23.91 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 138 run function {{own:day/kelda/prints_4_2}}
execute if score kelda/leads_4_t ht_day matches 140 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~23.37 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 142 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~22.83 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 144 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~22.29 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 146 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~21.75 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 148 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~21.21 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 150 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~20.67 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 152 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~20.13 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 154 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~19.59 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 156 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~19.05 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 158 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~18.51 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 160 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~17.97 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 162 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~17.43 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 164 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~16.89 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 166 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~16.35 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 168 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~15.81 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 170 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~15.27 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 172 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~14.73 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 174 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~14.19 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 176 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~13.65 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 178 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~13.11 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 180 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~12.57 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 182 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~12.03 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 182 run function {{own:day/kelda/prints_4_3}}
execute if score kelda/leads_4_t ht_day matches 184 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~11.49 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 186 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~10.95 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 188 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~10.41 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 190 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~9.87 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 192 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~9.33 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 194 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~8.79 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 196 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~8.25 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 198 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~7.71 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 200 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~7.17 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 202 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~6.63 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 204 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~6.09 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 206 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~5.55 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 208 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~5.01 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 210 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~4.47 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 212 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~3.93 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 214 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~3.39 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 216 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~2.85 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 218 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~2.31 ~0.00 ~-8.00 90 0
execute if score kelda/leads_4_t ht_day matches 220 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.77 ~0.00 ~-8.00 87 0
execute if score kelda/leads_4_t ht_day matches 222 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.24 ~0.00 ~-7.97 59 0
execute if score kelda/leads_4_t ht_day matches 224 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-7.60 19 0
execute if score kelda/leads_4_t ht_day matches 226 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-7.06 -0 0
execute if score kelda/leads_4_t ht_day matches 227 run function {{own:day/kelda/prints_4_4}}
execute if score kelda/leads_4_t ht_day matches 228 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-6.52 -0 0
execute if score kelda/leads_4_t ht_day matches 230 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-5.98 -0 0
execute if score kelda/leads_4_t ht_day matches 232 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-5.44 -0 0
execute if score kelda/leads_4_t ht_day matches 234 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-4.90 -0 0
execute if score kelda/leads_4_t ht_day matches 236 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-4.36 -0 0
execute if score kelda/leads_4_t ht_day matches 238 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-3.82 -0 0
execute if score kelda/leads_4_t ht_day matches 240 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-3.28 -0 0
execute if score kelda/leads_4_t ht_day matches 242 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-2.74 -0 0
execute if score kelda/leads_4_t ht_day matches 244 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-2.20 -0 0
execute if score kelda/leads_4_t ht_day matches 246 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-1.66 -0 0
execute if score kelda/leads_4_t ht_day matches 248 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-1.12 -0 0
execute if score kelda/leads_4_t ht_day matches 250 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-0.58 -0 0
execute if score kelda/leads_4_t ht_day matches 252 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~-0.04 -0 0
execute if score kelda/leads_4_t ht_day matches 253 run function {{own:day/kelda/prints_4_5}}
execute if score kelda/leads_4_t ht_day matches 254 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.00 ~0.00 ~0.20 -0 0
execute if score kelda/leads_4_t ht_day matches 255 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 1b
execute if score kelda/leads_4_t ht_day matches 255 run scoreboard players set kelda-lead ht_day 5
execute if score kelda/leads_4_t ht_day matches 255 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_4_t ht_day matches 255 run scoreboard players set kelda-call ht_day 0
execute if score kelda/leads_4_t ht_day matches 255 run schedule function {{own:day/kelda/listens}} 10t
execute if score kelda/leads_4_t ht_day matches ..255 run schedule function {{own:day/kelda/leads_4_tick}} 1t
