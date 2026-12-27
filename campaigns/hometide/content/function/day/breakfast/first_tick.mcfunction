# breakfast/first: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add breakfast/first_t ht_day 1
execute if score breakfast/first_t ht_day matches 0 run function {{own:day/seated}}
execute if score breakfast/first_t ht_day matches 0 run function {{own:day/faces/smiling}}
execute if score breakfast/first_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] -10.2 3.0
execute if score breakfast/first_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] 58.3 1.6
execute if score breakfast/first_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] 69.7 1.1
execute if score breakfast/first_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] 75.2 0.8
execute if score breakfast/first_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] 78.4 0.6
execute if score breakfast/first_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] -128.5 1.9
execute if score breakfast/first_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] -169.8 3.0
execute if score breakfast/first_t ht_day matches 0 run rotate @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] 101.6 0.6
execute if score breakfast/first_t ht_day matches 2 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 26
execute if score breakfast/first_t ht_day matches 42 run function {{own:day/breakfast/lid_off}}
execute if score breakfast/first_t ht_day matches 72 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.78 0 30
execute if score breakfast/first_t ht_day matches 72 run execute at @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.2
execute if score breakfast/first_t ht_day matches 73 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.7 0 30
execute if score breakfast/first_t ht_day matches 74 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.66 0 30
execute if score breakfast/first_t ht_day matches 75 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.74 0 30
execute if score breakfast/first_t ht_day matches 76 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.8 0 30
execute if score breakfast/first_t ht_day matches 77 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 30
execute if score breakfast/first_t ht_day matches 90 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.78 0 30
execute if score breakfast/first_t ht_day matches 90 run execute at @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.2
execute if score breakfast/first_t ht_day matches 91 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.7 0 30
execute if score breakfast/first_t ht_day matches 92 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.66 0 30
execute if score breakfast/first_t ht_day matches 93 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.74 0 30
execute if score breakfast/first_t ht_day matches 94 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.8 0 30
execute if score breakfast/first_t ht_day matches 95 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 30
execute if score breakfast/first_t ht_day matches 108 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.78 0 30
execute if score breakfast/first_t ht_day matches 108 run execute at @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.2
execute if score breakfast/first_t ht_day matches 109 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.7 0 30
execute if score breakfast/first_t ht_day matches 110 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.66 0 30
execute if score breakfast/first_t ht_day matches 111 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.74 0 30
execute if score breakfast/first_t ht_day matches 112 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.8 0 30
execute if score breakfast/first_t ht_day matches 113 run execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~0.1 ~-1 ~-1.84 0 30
execute if score breakfast/first_t ht_day matches 157 run rotate @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] -81.5 -19.6
execute if score breakfast/first_t ht_day matches 157 run rotate @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] -78.4 -25.8
execute if score breakfast/first_t ht_day matches 157 run rotate @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] -75.2 -31.5
execute if score breakfast/first_t ht_day matches 157 run rotate @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] -69.7 -39.7
execute if score breakfast/first_t ht_day matches 157 run rotate @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] -58.3 -51.5
execute if score breakfast/first_t ht_day matches 157 run rotate @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] -97.4 -17.1
execute if score breakfast/first_t ht_day matches 157 run rotate @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] -98.5 -19.6
execute if score breakfast/first_t ht_day matches 157 run rotate @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] -121.7 -51.5
execute if score breakfast/first_t ht_day matches ..306 run schedule function {{own:day/breakfast/first_tick}} 1t
