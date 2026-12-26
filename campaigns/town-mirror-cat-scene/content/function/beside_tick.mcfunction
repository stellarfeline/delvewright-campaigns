# beside: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add beside_t mcs 1
execute if score beside_t mcs matches 0 run execute as @a at @s run rotate @s facing {{pos:anchor/cat-sits}}
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_bernt,limit=1] -55.2 2.7
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_elin,limit=1] 55.2 2.7
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_kettil,limit=1] 70.8 1.6
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_magnhild,limit=1] -124.8 2.7
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_oskar,limit=1] -180.0 4.7
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_runa,limit=1] 124.8 2.7
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_vidar,limit=1] 109.2 1.6
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_inga,limit=1] 103.0 1.1
execute if score beside_t mcs matches 0 run data modify entity @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] profile set value {texture:"delvewright:npc/town-mirror-cat-scene/agathe-staring",model:"slim"}
execute if score beside_t mcs matches 0 run data modify entity @e[type=minecraft:mannequin,tag=mcs_bernt,limit=1] profile set value {texture:"delvewright:npc/town-mirror-cat-scene/bernt-staring",model:"wide"}
execute if score beside_t mcs matches 0 run data modify entity @e[type=minecraft:mannequin,tag=mcs_elin,limit=1] profile set value {texture:"delvewright:npc/town-mirror-cat-scene/elin-staring",model:"slim"}
execute if score beside_t mcs matches 0 run data modify entity @e[type=minecraft:mannequin,tag=mcs_inga,limit=1] profile set value {texture:"delvewright:npc/town-mirror-cat-scene/inga-staring",model:"slim"}
execute if score beside_t mcs matches 0 run data modify entity @e[type=minecraft:mannequin,tag=mcs_kettil,limit=1] profile set value {texture:"delvewright:npc/town-mirror-cat-scene/kettil-staring",model:"wide"}
execute if score beside_t mcs matches 0 run data modify entity @e[type=minecraft:mannequin,tag=mcs_magnhild,limit=1] profile set value {texture:"delvewright:npc/town-mirror-cat-scene/magnhild-staring",model:"slim"}
execute if score beside_t mcs matches 0 run data modify entity @e[type=minecraft:mannequin,tag=mcs_oskar,limit=1] profile set value {texture:"delvewright:npc/town-mirror-cat-scene/oskar-staring",model:"wide"}
execute if score beside_t mcs matches 0 run data modify entity @e[type=minecraft:mannequin,tag=mcs_runa,limit=1] profile set value {texture:"delvewright:npc/town-mirror-cat-scene/runa-staring",model:"slim"}
execute if score beside_t mcs matches 0 run data modify entity @e[type=minecraft:mannequin,tag=mcs_vidar,limit=1] profile set value {texture:"delvewright:npc/town-mirror-cat-scene/vidar-staring",model:"wide"}
execute if score beside_t mcs matches 14 run function {{own:cat_in}}
execute if score beside_t mcs matches 15 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~1.248 ~1.88 180 0
execute if score beside_t mcs matches 16 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~1.092 ~1.66 180 0
execute if score beside_t mcs matches 17 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~0.832 ~1.44 180 0
execute if score beside_t mcs matches 18 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~0.468 ~1.22 180 0
execute if score beside_t mcs matches 19 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~-1 ~ ~1 180 0
execute if score beside_t mcs matches 19 run execute at @e[type=minecraft:cat,tag=mcs_cat,limit=1] run playsound minecraft:block.wool.fall neutral @a ~ ~ ~ 2 0.8
execute if score beside_t mcs matches 19 run execute at @e[type=minecraft:cat,tag=mcs_cat,limit=1] run playsound minecraft:block.wool.step neutral @a ~ ~ ~ 2 0.6
execute if score beside_t mcs matches 34 run data modify entity @e[type=minecraft:cat,tag=mcs_cat,limit=1] Sitting set value 1b
execute if score beside_t mcs matches 36 run function {{own:click_in}}
execute if score beside_t mcs matches 36 run scoreboard players set clicks mcs 0
execute if score beside_t mcs matches 36 run scoreboard players set rest mcs 0
execute if score beside_t mcs matches 36 run scoreboard players set purr mcs 0
execute if score beside_t mcs matches 36 run function {{own:listen}}
execute if score beside_t mcs matches ..60 run schedule function {{own:beside_tick}} 1t
