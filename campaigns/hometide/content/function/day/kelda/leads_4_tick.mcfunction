# kelda/leads_4: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_4_t ht_day 1
execute if score kelda/leads_4_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_4_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_4_t ht_day matches 0 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 0b
execute if score kelda/leads_4_t ht_day matches 2 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.13 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 4 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.59 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 6 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.05 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 8 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.51 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 10 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~58.97 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 12 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~58.43 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 14 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~57.89 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 16 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~57.35 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 18 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~56.81 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 20 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~56.27 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 22 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~55.73 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 24 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~55.19 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 26 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~54.65 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 28 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~54.11 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 30 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~53.57 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 32 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~53.03 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 34 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~52.49 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 36 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~51.95 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 38 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~51.41 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 40 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~50.87 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 42 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~50.33 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 44 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~49.79 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 46 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~49.25 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 48 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~48.71 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 49 run function {{own:day/kelda/prints_4_0}}
execute if score kelda/leads_4_t ht_day matches 50 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~48.17 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 52 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~47.63 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 54 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~47.09 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 56 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~46.55 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 58 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~46.01 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 60 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~45.47 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 62 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~44.93 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 64 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~44.39 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 66 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~43.85 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 68 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~43.31 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 70 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~42.77 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 72 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~42.23 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 74 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~41.69 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 76 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~41.15 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 78 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~40.61 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 80 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~40.07 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 82 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~39.53 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 84 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~38.99 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 86 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~38.45 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 88 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~37.91 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 90 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~37.37 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 92 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~36.83 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 93 run function {{own:day/kelda/prints_4_1}}
execute if score kelda/leads_4_t ht_day matches 94 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~36.29 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 96 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~35.75 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 98 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~35.21 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 100 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~34.67 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 102 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~34.13 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 104 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~33.59 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 106 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~33.05 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 108 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~32.51 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 110 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~31.97 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 112 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~31.43 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 114 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~30.89 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 116 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~30.35 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 118 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~29.81 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 120 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~29.27 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 122 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~28.73 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 124 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~28.19 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 126 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~27.65 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 128 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~27.11 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 130 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~26.57 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 132 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~26.03 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 134 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~25.49 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 136 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~24.95 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 138 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~24.41 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 138 run function {{own:day/kelda/prints_4_2}}
execute if score kelda/leads_4_t ht_day matches 140 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~23.87 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 142 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~23.33 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 144 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~22.79 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 146 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~22.25 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 148 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~21.71 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 150 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~21.17 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 152 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~20.63 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 154 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~20.09 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 156 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~19.55 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 158 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~19.01 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 160 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~18.47 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 162 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~17.93 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 164 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~17.39 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 166 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~16.85 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 168 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~16.31 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 170 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~15.77 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 172 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~15.23 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 174 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~14.69 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 176 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~14.15 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 178 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~13.61 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 180 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~13.07 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 182 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~12.53 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 182 run function {{own:day/kelda/prints_4_3}}
execute if score kelda/leads_4_t ht_day matches 184 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~11.99 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 186 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~11.45 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 188 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~10.91 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 190 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~10.37 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 192 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~9.83 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 194 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~9.29 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 196 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~8.75 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 198 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~8.21 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 200 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~7.67 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 202 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~7.13 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 204 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~6.59 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 206 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~6.05 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 208 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~5.51 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 210 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~4.97 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 212 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~4.43 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 214 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~3.89 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 216 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~3.35 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 218 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~2.81 ~0.00 ~-7.50 90 0
execute if score kelda/leads_4_t ht_day matches 220 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~2.27 ~0.00 ~-7.50 87 0
execute if score kelda/leads_4_t ht_day matches 222 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.74 ~0.00 ~-7.47 59 0
execute if score kelda/leads_4_t ht_day matches 224 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-7.10 19 0
execute if score kelda/leads_4_t ht_day matches 226 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-6.56 -0 0
execute if score kelda/leads_4_t ht_day matches 227 run function {{own:day/kelda/prints_4_4}}
execute if score kelda/leads_4_t ht_day matches 228 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-6.02 -0 0
execute if score kelda/leads_4_t ht_day matches 230 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-5.48 -0 0
execute if score kelda/leads_4_t ht_day matches 232 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-4.94 -0 0
execute if score kelda/leads_4_t ht_day matches 234 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-4.40 -0 0
execute if score kelda/leads_4_t ht_day matches 236 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-3.86 -0 0
execute if score kelda/leads_4_t ht_day matches 238 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-3.32 -0 0
execute if score kelda/leads_4_t ht_day matches 240 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-2.78 -0 0
execute if score kelda/leads_4_t ht_day matches 242 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-2.24 -0 0
execute if score kelda/leads_4_t ht_day matches 244 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-1.70 -0 0
execute if score kelda/leads_4_t ht_day matches 246 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-1.16 -0 0
execute if score kelda/leads_4_t ht_day matches 248 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-0.62 -0 0
execute if score kelda/leads_4_t ht_day matches 250 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~-0.08 -0 0
execute if score kelda/leads_4_t ht_day matches 252 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~0.46 -0 0
execute if score kelda/leads_4_t ht_day matches 253 run function {{own:day/kelda/prints_4_5}}
execute if score kelda/leads_4_t ht_day matches 254 run execute positioned {{pos:anchor/node-road-45}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.50 ~0.00 ~0.70 -0 0
execute if score kelda/leads_4_t ht_day matches 255 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 1b
execute if score kelda/leads_4_t ht_day matches 255 run scoreboard players set kelda-lead ht_day 5
execute if score kelda/leads_4_t ht_day matches 255 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_4_t ht_day matches 255 run scoreboard players set kelda-call ht_day 0
execute if score kelda/leads_4_t ht_day matches 255 run schedule function {{own:day/kelda/listens}} 10t
execute if score kelda/leads_4_t ht_day matches ..255 run schedule function {{own:day/kelda/leads_4_tick}} 1t
