# beside: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add beside_t mcs 1
execute if score beside_t mcs matches 0 run execute as @a positioned {{pos:anchor/base}} anchored eyes run rotate @s facing ~0.5 ~0.45 ~0.55
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_bernt,limit=1] -35.7 3.8
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_elin,limit=1] 47.2 3.2
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_kettil,limit=1] 65.1 2.0
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_magnhild,limit=1] 72.8 1.4
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_oskar,limit=1] 77.0 1.1
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_runa,limit=1] -119.1 2.3
execute if score beside_t mcs matches 0 run rotate @e[type=minecraft:mannequin,tag=mcs_vidar,limit=1] -144.3 3.8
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
execute if score beside_t mcs matches 3 run execute as @a positioned {{pos:anchor/base}} anchored eyes run rotate @s facing ~0.5 ~0.45 ~0.55
execute if score beside_t mcs matches 14 run function {{own:cat-scene/cat_in}}
execute if score beside_t mcs matches 15 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~0.5 ~1.248 ~2.11 180.0 0
execute if score beside_t mcs matches 16 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~0.5 ~1.092 ~1.72 180.0 0
execute if score beside_t mcs matches 17 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~0.5 ~0.832 ~1.33 180.0 0
execute if score beside_t mcs matches 18 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~0.5 ~0.468 ~0.94 180.0 0
execute if score beside_t mcs matches 19 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:cat,tag=mcs_cat,limit=1] ~0.5 ~ ~0.55 110.1 0
execute if score beside_t mcs matches 19 run execute at @e[type=minecraft:cat,tag=mcs_cat,limit=1] run playsound minecraft:block.wool.fall neutral @a ~ ~ ~ 2 0.8
execute if score beside_t mcs matches 19 run execute at @e[type=minecraft:cat,tag=mcs_cat,limit=1] run playsound minecraft:block.wool.step neutral @a ~ ~ ~ 2 0.6
execute if score beside_t mcs matches 34 run data modify entity @e[type=minecraft:cat,tag=mcs_cat,limit=1] Sitting set value 1b
execute if score beside_t mcs matches 36 run function {{own:cat-scene/click_in}}
execute if score beside_t mcs matches 36 run scoreboard players set clicks mcs 0
execute if score beside_t mcs matches 36 run scoreboard players set rest mcs 0
execute if score beside_t mcs matches 36 run scoreboard players set purr mcs 0
execute if score beside_t mcs matches 36 run function {{own:cat-scene/listen}}
execute if score beside_t mcs matches ..60 run schedule function {{own:cat-scene/beside_tick}} 1t
