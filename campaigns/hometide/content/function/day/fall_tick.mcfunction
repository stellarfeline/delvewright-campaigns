# fall: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add fall_t ht_day 1
execute if score fall_t ht_day matches 100 run rotate @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] -46.3 -5.4
execute if score fall_t ht_day matches 100 run rotate @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] -0.0 -7.7
execute if score fall_t ht_day matches 100 run rotate @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] 32.1 -6.6
execute if score fall_t ht_day matches 100 run rotate @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] 51.5 -4.8
execute if score fall_t ht_day matches 100 run rotate @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] 62.0 -3.6
execute if score fall_t ht_day matches 100 run rotate @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] -95.6 -4.6
execute if score fall_t ht_day matches 100 run rotate @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] -98.9 -7.3
execute if score fall_t ht_day matches 100 run rotate @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] 95.0 -4.1
execute if score fall_t ht_day matches 115 run data modify entity @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] profile set value {texture:"delvewright:npc/hometide/elin-peeled",model:"slim"}
execute if score fall_t ht_day matches 115 run execute at @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] run particle minecraft:falling_water ~ ~0.9 ~ 0.2 0.2 0.2 0 24
execute if score fall_t ht_day matches 115 run execute at @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] run playsound minecraft:block.honey_block.break hostile @a ~ ~ ~ 1.6 0.6
execute if score fall_t ht_day matches 126 run data modify entity @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] profile set value {texture:"delvewright:npc/hometide/oskar-peeled",model:"wide"}
execute if score fall_t ht_day matches 126 run execute at @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] run particle minecraft:falling_water ~ ~0.9 ~ 0.2 0.2 0.2 0 24
execute if score fall_t ht_day matches 126 run execute at @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] run playsound minecraft:block.honey_block.break hostile @a ~ ~ ~ 1.6 0.6
execute if score fall_t ht_day matches 137 run data modify entity @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] profile set value {texture:"delvewright:npc/hometide/vidar-peeled",model:"wide"}
execute if score fall_t ht_day matches 137 run execute at @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] run particle minecraft:falling_water ~ ~0.9 ~ 0.2 0.2 0.2 0 24
execute if score fall_t ht_day matches 137 run execute at @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] run playsound minecraft:block.honey_block.break hostile @a ~ ~ ~ 1.6 0.6
execute if score fall_t ht_day matches 148 run data modify entity @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] profile set value {texture:"delvewright:npc/hometide/magnhild-peeled",model:"slim"}
execute if score fall_t ht_day matches 148 run execute at @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] run particle minecraft:falling_water ~ ~0.9 ~ 0.2 0.2 0.2 0 24
execute if score fall_t ht_day matches 148 run execute at @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] run playsound minecraft:block.honey_block.break hostile @a ~ ~ ~ 1.6 0.6
execute if score fall_t ht_day matches 159 run data modify entity @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] profile set value {texture:"delvewright:npc/hometide/bernt-peeled",model:"wide"}
execute if score fall_t ht_day matches 159 run execute at @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] run particle minecraft:falling_water ~ ~0.9 ~ 0.2 0.2 0.2 0 24
execute if score fall_t ht_day matches 159 run execute at @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] run playsound minecraft:block.honey_block.break hostile @a ~ ~ ~ 1.6 0.6
execute if score fall_t ht_day matches 171 run function {{own:day/faces/peeled}}
execute if score fall_t ht_day matches 171 run rotate @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] -10.2 3.0
execute if score fall_t ht_day matches 171 run rotate @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] 58.3 1.6
execute if score fall_t ht_day matches 171 run rotate @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] 69.7 1.1
execute if score fall_t ht_day matches 171 run rotate @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] 75.2 0.8
execute if score fall_t ht_day matches 171 run rotate @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] 78.4 0.6
execute if score fall_t ht_day matches 171 run rotate @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] -128.5 1.9
execute if score fall_t ht_day matches 171 run rotate @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] -169.8 3.0
execute if score fall_t ht_day matches 171 run rotate @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] 101.6 0.6
execute if score fall_t ht_day matches 171 run execute as @a at @s run playsound minecraft:entity.warden.heartbeat record @s ~ ~ ~ 1.0 0.8
execute if score fall_t ht_day matches ..202 run schedule function {{own:day/fall_tick}} 1t
