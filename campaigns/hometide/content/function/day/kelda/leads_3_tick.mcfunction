# kelda/leads_3: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_3_t ht_day 1
execute if score kelda/leads_3_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_3_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_3_t ht_day matches 0 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 0b
execute if score kelda/leads_3_t ht_day matches 2 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~22.95 -180 0
execute if score kelda/leads_3_t ht_day matches 4 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~22.41 -180 0
execute if score kelda/leads_3_t ht_day matches 6 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~21.87 -180 0
execute if score kelda/leads_3_t ht_day matches 8 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~21.33 -180 0
execute if score kelda/leads_3_t ht_day matches 10 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~20.79 -180 0
execute if score kelda/leads_3_t ht_day matches 12 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~20.25 -180 0
execute if score kelda/leads_3_t ht_day matches 14 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~19.71 -180 0
execute if score kelda/leads_3_t ht_day matches 16 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~19.17 -180 0
execute if score kelda/leads_3_t ht_day matches 18 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~18.63 -180 0
execute if score kelda/leads_3_t ht_day matches 20 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~18.09 -180 0
execute if score kelda/leads_3_t ht_day matches 22 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~17.55 -180 0
execute if score kelda/leads_3_t ht_day matches 24 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~17.01 -180 0
execute if score kelda/leads_3_t ht_day matches 26 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~16.47 -180 0
execute if score kelda/leads_3_t ht_day matches 28 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~15.93 -180 0
execute if score kelda/leads_3_t ht_day matches 30 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~15.39 -180 0
execute if score kelda/leads_3_t ht_day matches 32 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.50 ~0.00 ~14.85 178 0
execute if score kelda/leads_3_t ht_day matches 34 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.47 ~0.00 ~14.31 174 0
execute if score kelda/leads_3_t ht_day matches 36 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.39 ~0.00 ~13.78 171 0
execute if score kelda/leads_3_t ht_day matches 38 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.30 ~0.00 ~13.25 171 0
execute if score kelda/leads_3_t ht_day matches 40 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.22 ~0.00 ~12.71 171 0
execute if score kelda/leads_3_t ht_day matches 42 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.15 ~0.00 ~12.18 171 0
execute if score kelda/leads_3_t ht_day matches 44 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~61.06 ~0.00 ~11.64 171 0
execute if score kelda/leads_3_t ht_day matches 46 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.98 ~0.00 ~11.11 171 0
execute if score kelda/leads_3_t ht_day matches 48 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.89 ~0.00 ~10.58 171 0
execute if score kelda/leads_3_t ht_day matches 48 run function {{own:day/kelda/prints_3_0}}
execute if score kelda/leads_3_t ht_day matches 50 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.81 ~0.00 ~10.04 171 0
execute if score kelda/leads_3_t ht_day matches 52 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.74 ~0.00 ~9.51 171 0
execute if score kelda/leads_3_t ht_day matches 54 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.65 ~0.00 ~8.98 171 0
execute if score kelda/leads_3_t ht_day matches 56 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.57 ~0.00 ~8.44 171 0
execute if score kelda/leads_3_t ht_day matches 58 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.48 ~0.00 ~7.91 171 0
execute if score kelda/leads_3_t ht_day matches 60 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.40 ~0.00 ~7.37 171 0
execute if score kelda/leads_3_t ht_day matches 62 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.33 ~0.00 ~6.84 171 0
execute if score kelda/leads_3_t ht_day matches 64 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.24 ~0.00 ~6.31 171 0
execute if score kelda/leads_3_t ht_day matches 66 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.16 ~0.00 ~5.77 171 0
execute if score kelda/leads_3_t ht_day matches 68 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~60.07 ~0.00 ~5.24 171 0
execute if score kelda/leads_3_t ht_day matches 70 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.99 ~0.00 ~4.71 171 0
execute if score kelda/leads_3_t ht_day matches 72 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.92 ~0.00 ~4.17 171 0
execute if score kelda/leads_3_t ht_day matches 74 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.83 ~0.00 ~3.64 171 0
execute if score kelda/leads_3_t ht_day matches 76 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.75 ~0.00 ~3.10 171 0
execute if score kelda/leads_3_t ht_day matches 78 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.66 ~0.00 ~2.57 171 0
execute if score kelda/leads_3_t ht_day matches 80 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.58 ~0.00 ~2.04 160 0
execute if score kelda/leads_3_t ht_day matches 82 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~59.42 ~0.00 ~1.57 128 0
execute if score kelda/leads_3_t ht_day matches 84 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~58.89 ~0.00 ~1.50 97 0
execute if score kelda/leads_3_t ht_day matches 86 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~58.35 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 88 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~57.81 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 90 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~57.27 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 92 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~56.73 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 93 run function {{own:day/kelda/prints_3_1}}
execute if score kelda/leads_3_t ht_day matches 94 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~56.19 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 96 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~55.65 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 98 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~55.11 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 100 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~54.57 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 102 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~54.03 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 104 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~53.49 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 106 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~52.95 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 108 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~52.41 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 110 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~51.87 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 112 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~51.33 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 114 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~50.79 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 116 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~50.25 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 118 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~49.71 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 120 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~49.17 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 122 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~48.63 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 124 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~48.09 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 126 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~47.55 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 128 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~47.01 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 130 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~46.47 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 132 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~45.93 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 134 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~45.39 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 136 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~44.85 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 137 run function {{own:day/kelda/prints_3_2}}
execute if score kelda/leads_3_t ht_day matches 138 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~44.31 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 140 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~43.77 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 142 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~43.23 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 144 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~42.69 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 146 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~42.15 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 148 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~41.61 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 150 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~41.07 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 152 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~40.53 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 154 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~39.99 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 156 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~39.45 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 158 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~38.91 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 160 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~38.37 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 162 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~37.83 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 164 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~37.29 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 166 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~36.75 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 168 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~36.21 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 170 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~35.67 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 172 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~35.13 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 174 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~34.59 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 176 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~34.05 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 178 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~33.51 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 180 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~32.97 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 182 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~32.43 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 182 run function {{own:day/kelda/prints_3_3}}
execute if score kelda/leads_3_t ht_day matches 184 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~31.89 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 186 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~31.35 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 188 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~30.81 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 190 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~30.27 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 192 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~29.73 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 194 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~29.19 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 196 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~28.65 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 198 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~28.11 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 200 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~27.57 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 202 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~27.03 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 204 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~26.49 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 206 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~25.95 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 208 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~25.41 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 210 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~24.87 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 212 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~24.33 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 214 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~23.79 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 216 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~23.25 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 218 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~22.71 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 220 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~22.17 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 222 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~21.63 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 224 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~21.09 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 226 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~20.55 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 226 run function {{own:day/kelda/prints_3_4}}
execute if score kelda/leads_3_t ht_day matches 228 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~20.01 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 230 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~19.47 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 232 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~18.93 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 234 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~18.39 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 236 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~17.85 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 238 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~17.31 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 240 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~16.77 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 242 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~16.23 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 244 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~15.69 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 246 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~15.15 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 248 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~14.61 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 250 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~14.07 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 252 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~13.53 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 254 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~12.99 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 256 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~12.45 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 258 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~11.91 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 260 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~11.37 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 262 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~10.83 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 264 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~10.29 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 266 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~9.75 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 268 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~9.21 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 270 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~8.67 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 271 run function {{own:day/kelda/prints_3_5}}
execute if score kelda/leads_3_t ht_day matches 272 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~8.13 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 274 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~7.59 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 276 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~7.05 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 278 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~6.51 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 280 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~5.97 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 282 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~5.43 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 284 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~4.89 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 286 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~4.35 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 288 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~3.81 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 290 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~3.27 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 292 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~2.73 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 294 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~2.19 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 296 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.65 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 298 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~1.11 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 300 run execute positioned {{pos:anchor/node-road-top}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~0.67 ~0.00 ~1.50 90 0
execute if score kelda/leads_3_t ht_day matches 300 run function {{own:day/kelda/prints_3_6}}
execute if score kelda/leads_3_t ht_day matches 302 run data modify entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] Sitting set value 1b
execute if score kelda/leads_3_t ht_day matches 302 run scoreboard players set kelda-lead ht_day 4
execute if score kelda/leads_3_t ht_day matches 302 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_3_t ht_day matches 302 run scoreboard players set kelda-call ht_day 0
execute if score kelda/leads_3_t ht_day matches 302 run schedule function {{own:day/kelda/listens}} 10t
execute if score kelda/leads_3_t ht_day matches ..302 run schedule function {{own:day/kelda/leads_3_tick}} 1t
