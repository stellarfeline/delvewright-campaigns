# kelda/leads_3: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_3_t ht_day 1
execute if score kelda/leads_3_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_3_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_3_t ht_day matches 0 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 0b
execute if score kelda/leads_3_t ht_day matches 2 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~22.45 -180 0
execute if score kelda/leads_3_t ht_day matches 4 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~21.91 -180 0
execute if score kelda/leads_3_t ht_day matches 6 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~21.37 -180 0
execute if score kelda/leads_3_t ht_day matches 8 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~20.83 -180 0
execute if score kelda/leads_3_t ht_day matches 10 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~20.29 -180 0
execute if score kelda/leads_3_t ht_day matches 12 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~19.75 -180 0
execute if score kelda/leads_3_t ht_day matches 14 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~19.21 -180 0
execute if score kelda/leads_3_t ht_day matches 16 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~18.67 -180 0
execute if score kelda/leads_3_t ht_day matches 18 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~18.13 -180 0
execute if score kelda/leads_3_t ht_day matches 20 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~17.59 -180 0
execute if score kelda/leads_3_t ht_day matches 22 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~17.05 -180 0
execute if score kelda/leads_3_t ht_day matches 24 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~16.51 -180 0
execute if score kelda/leads_3_t ht_day matches 26 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~15.97 -180 0
execute if score kelda/leads_3_t ht_day matches 28 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~15.43 -180 0
execute if score kelda/leads_3_t ht_day matches 30 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~14.89 -180 0
execute if score kelda/leads_3_t ht_day matches 32 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.00 ~0.00 ~14.35 178 0
execute if score kelda/leads_3_t ht_day matches 34 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.97 ~0.00 ~13.81 174 0
execute if score kelda/leads_3_t ht_day matches 36 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.89 ~0.00 ~13.28 171 0
execute if score kelda/leads_3_t ht_day matches 38 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.80 ~0.00 ~12.75 171 0
execute if score kelda/leads_3_t ht_day matches 40 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.72 ~0.00 ~12.21 171 0
execute if score kelda/leads_3_t ht_day matches 42 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.65 ~0.00 ~11.68 171 0
execute if score kelda/leads_3_t ht_day matches 44 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.56 ~0.00 ~11.14 171 0
execute if score kelda/leads_3_t ht_day matches 46 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.48 ~0.00 ~10.61 171 0
execute if score kelda/leads_3_t ht_day matches 48 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.39 ~0.00 ~10.08 171 0
execute if score kelda/leads_3_t ht_day matches 48 run function {{own:day/kelda/prints_3_0}}
execute if score kelda/leads_3_t ht_day matches 50 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.31 ~0.00 ~9.54 171 0
execute if score kelda/leads_3_t ht_day matches 52 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.24 ~0.00 ~9.01 171 0
execute if score kelda/leads_3_t ht_day matches 54 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.15 ~0.00 ~8.48 171 0
execute if score kelda/leads_3_t ht_day matches 56 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.07 ~0.00 ~7.94 171 0
execute if score kelda/leads_3_t ht_day matches 58 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.98 ~0.00 ~7.41 171 0
execute if score kelda/leads_3_t ht_day matches 60 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.90 ~0.00 ~6.87 171 0
execute if score kelda/leads_3_t ht_day matches 62 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.83 ~0.00 ~6.34 171 0
execute if score kelda/leads_3_t ht_day matches 64 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.74 ~0.00 ~5.81 171 0
execute if score kelda/leads_3_t ht_day matches 66 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.66 ~0.00 ~5.27 171 0
execute if score kelda/leads_3_t ht_day matches 68 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.57 ~0.00 ~4.74 171 0
execute if score kelda/leads_3_t ht_day matches 70 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.49 ~0.00 ~4.21 171 0
execute if score kelda/leads_3_t ht_day matches 72 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.42 ~0.00 ~3.67 171 0
execute if score kelda/leads_3_t ht_day matches 74 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.33 ~0.00 ~3.14 171 0
execute if score kelda/leads_3_t ht_day matches 76 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.25 ~0.00 ~2.60 171 0
execute if score kelda/leads_3_t ht_day matches 78 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.16 ~0.00 ~2.07 171 0
execute if score kelda/leads_3_t ht_day matches 80 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.08 ~0.00 ~1.54 160 0
execute if score kelda/leads_3_t ht_day matches 82 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~58.92 ~0.00 ~1.07 128 0
execute if score kelda/leads_3_t ht_day matches 84 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~58.39 ~0.00 ~1.00 97 0
execute if score kelda/leads_3_t ht_day matches 86 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~57.85 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 88 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~57.31 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 90 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~56.77 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 92 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~56.23 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 93 run function {{own:day/kelda/prints_3_1}}
execute if score kelda/leads_3_t ht_day matches 94 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~55.69 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 96 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~55.15 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 98 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~54.61 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 100 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~54.07 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 102 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~53.53 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 104 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~52.99 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 106 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~52.45 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 108 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~51.91 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 110 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~51.37 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 112 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~50.83 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 114 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~50.29 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 116 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~49.75 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 118 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~49.21 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 120 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~48.67 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 122 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~48.13 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 124 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~47.59 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 126 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~47.05 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 128 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~46.51 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 130 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~45.97 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 132 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~45.43 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 134 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~44.89 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 136 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~44.35 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 137 run function {{own:day/kelda/prints_3_2}}
execute if score kelda/leads_3_t ht_day matches 138 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~43.81 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 140 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~43.27 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 142 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~42.73 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 144 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~42.19 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 146 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~41.65 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 148 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~41.11 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 150 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~40.57 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 152 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~40.03 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 154 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~39.49 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 156 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~38.95 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 158 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~38.41 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 160 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~37.87 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 162 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~37.33 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 164 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~36.79 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 166 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~36.25 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 168 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~35.71 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 170 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~35.17 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 172 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~34.63 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 174 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~34.09 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 176 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~33.55 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 178 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~33.01 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 180 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~32.47 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 182 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~31.93 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 182 run function {{own:day/kelda/prints_3_3}}
execute if score kelda/leads_3_t ht_day matches 184 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~31.39 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 186 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~30.85 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 188 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~30.31 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 190 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~29.77 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 192 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~29.23 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 194 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~28.69 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 196 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~28.15 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 198 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~27.61 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 200 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~27.07 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 202 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~26.53 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 204 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~25.99 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 206 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~25.45 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 208 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~24.91 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 210 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~24.37 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 212 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~23.83 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 214 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~23.29 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 216 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~22.75 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 218 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~22.21 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 220 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~21.67 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 222 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~21.13 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 224 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~20.59 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 226 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~20.05 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 226 run function {{own:day/kelda/prints_3_4}}
execute if score kelda/leads_3_t ht_day matches 228 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~19.51 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 230 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~18.97 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 232 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~18.43 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 234 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~17.89 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 236 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~17.35 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 238 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~16.81 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 240 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~16.27 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 242 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~15.73 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 244 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~15.19 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 246 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~14.65 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 248 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~14.11 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 250 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~13.57 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 252 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~13.03 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 254 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~12.49 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 256 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~11.95 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 258 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~11.41 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 260 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~10.87 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 262 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~10.33 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 264 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~9.79 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 266 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~9.25 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 268 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~8.71 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 270 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~8.17 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 271 run function {{own:day/kelda/prints_3_5}}
execute if score kelda/leads_3_t ht_day matches 272 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~7.63 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 274 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~7.09 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 276 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~6.55 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 278 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~6.01 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 280 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~5.47 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 282 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~4.93 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 284 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~4.39 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 286 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~3.85 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 288 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~3.31 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 290 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~2.77 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 292 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~2.23 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 294 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.69 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 296 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.15 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 298 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~0.61 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 300 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~0.17 ~0.00 ~1.00 90 0
execute if score kelda/leads_3_t ht_day matches 300 run function {{own:day/kelda/prints_3_6}}
execute if score kelda/leads_3_t ht_day matches 302 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 1b
execute if score kelda/leads_3_t ht_day matches 302 run scoreboard players set kelda-lead ht_day 4
execute if score kelda/leads_3_t ht_day matches 302 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_3_t ht_day matches 302 run scoreboard players set kelda-call ht_day 0
execute if score kelda/leads_3_t ht_day matches 302 run schedule function {{own:day/kelda/listens}} 10t
execute if score kelda/leads_3_t ht_day matches ..302 run schedule function {{own:day/kelda/leads_3_tick}} 1t
