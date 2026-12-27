# stone_first: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add stone_first_t ht_day 1
execute if score stone_first_t ht_day matches 1 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_whet,limit=1] run function {{own:day/end/make_whet}}
execute if score stone_first_t ht_day matches 1 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_smith,limit=1] run function {{own:day/end/make_smith}}
execute if score stone_first_t ht_day matches 2 run execute unless entity @e[type=minecraft:item_display,tag=ht_end_blade,limit=1] run function {{own:day/end/make_blade}}
execute if score stone_first_t ht_day matches 4 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_whet,limit=1] run function {{own:day/end/make_whet}}
execute if score stone_first_t ht_day matches 4 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_smith,limit=1] run function {{own:day/end/make_smith}}
execute if score stone_first_t ht_day matches 5 run execute unless entity @e[type=minecraft:item_display,tag=ht_end_blade,limit=1] run function {{own:day/end/make_blade}}
execute if score stone_first_t ht_day matches 7 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_whet,limit=1] run function {{own:day/end/make_whet}}
execute if score stone_first_t ht_day matches 7 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_smith,limit=1] run function {{own:day/end/make_smith}}
execute if score stone_first_t ht_day matches 8 run execute unless entity @e[type=minecraft:item_display,tag=ht_end_blade,limit=1] run function {{own:day/end/make_blade}}
execute if score stone_first_t ht_day matches 10 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_whet,limit=1] run function {{own:day/end/make_whet}}
execute if score stone_first_t ht_day matches 10 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_smith,limit=1] run function {{own:day/end/make_smith}}
execute if score stone_first_t ht_day matches 11 run execute unless entity @e[type=minecraft:item_display,tag=ht_end_blade,limit=1] run function {{own:day/end/make_blade}}
execute if score stone_first_t ht_day matches 13 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_whet,limit=1] run function {{own:day/end/make_whet}}
execute if score stone_first_t ht_day matches 13 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_smith,limit=1] run function {{own:day/end/make_smith}}
execute if score stone_first_t ht_day matches 14 run execute unless entity @e[type=minecraft:item_display,tag=ht_end_blade,limit=1] run function {{own:day/end/make_blade}}
execute if score stone_first_t ht_day matches 16 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_whet,limit=1] run function {{own:day/end/make_whet}}
execute if score stone_first_t ht_day matches 16 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_smith,limit=1] run function {{own:day/end/make_smith}}
execute if score stone_first_t ht_day matches 17 run execute unless entity @e[type=minecraft:item_display,tag=ht_end_blade,limit=1] run function {{own:day/end/make_blade}}
execute if score stone_first_t ht_day matches 19 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_whet,limit=1] run function {{own:day/end/make_whet}}
execute if score stone_first_t ht_day matches 19 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_smith,limit=1] run function {{own:day/end/make_smith}}
execute if score stone_first_t ht_day matches 20 run execute unless entity @e[type=minecraft:item_display,tag=ht_end_blade,limit=1] run function {{own:day/end/make_blade}}
execute if score stone_first_t ht_day matches 20 run execute as @a at @s run playsound minecraft:block.grindstone.use record @s ~ ~ ~ 0.7 0.95
execute if score stone_first_t ht_day matches 22 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_whet,limit=1] run function {{own:day/end/make_whet}}
execute if score stone_first_t ht_day matches 22 run execute unless entity @e[type=minecraft:mannequin,tag=ht_end_smith,limit=1] run function {{own:day/end/make_smith}}
execute if score stone_first_t ht_day matches 23 run execute unless entity @e[type=minecraft:item_display,tag=ht_end_blade,limit=1] run function {{own:day/end/make_blade}}
execute if score stone_first_t ht_day matches 28 run execute as @a at @s run playsound minecraft:block.grindstone.use record @s ~ ~ ~ 0.7 0.97
execute if score stone_first_t ht_day matches 36 run execute as @a at @s run playsound minecraft:block.grindstone.use record @s ~ ~ ~ 0.7 0.99
execute if score stone_first_t ht_day matches 44 run execute as @a at @s run playsound minecraft:block.grindstone.use record @s ~ ~ ~ 0.7 1.01
execute if score stone_first_t ht_day matches 52 run execute as @a at @s run playsound minecraft:block.grindstone.use record @s ~ ~ ~ 0.7 1.03
execute if score stone_first_t ht_day matches 60 run execute as @a at @s run playsound minecraft:block.grindstone.use record @s ~ ~ ~ 0.7 1.05
execute if score stone_first_t ht_day matches 68 run execute as @a at @s run playsound minecraft:block.grindstone.use record @s ~ ~ ~ 0.7 1.07
execute if score stone_first_t ht_day matches 161 run function {{own:day/end/gone}}
execute if score stone_first_t ht_day matches ..161 run schedule function {{own:day/stone_first_tick}} 1t
