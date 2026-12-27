# kelda/push: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/push_t ht_day 1
execute if score kelda/push_t ht_day matches 17 run execute positioned {{pos:anchor/cat-bench}} run tp @e[type=minecraft:item_display,tag=ht_given,limit=1] ~0.5 ~0.56 ~0.66
execute if score kelda/push_t ht_day matches 17 run execute positioned {{pos:anchor/cat-bench}} run playsound minecraft:block.wood.place neutral @a ~ ~ ~ 0.5 1.9
execute if score kelda/push_t ht_day matches 26 run execute positioned {{pos:anchor/cat-bench}} run tp @e[type=minecraft:item_display,tag=ht_given,limit=1] ~0.5 ~0.56 ~0.84
execute if score kelda/push_t ht_day matches 26 run execute positioned {{pos:anchor/cat-bench}} run playsound minecraft:block.wood.place neutral @a ~ ~ ~ 0.5 1.9
execute if score kelda/push_t ht_day matches 32 run execute positioned {{pos:anchor/cat-bench}} run tp @e[type=minecraft:item_display,tag=ht_given,limit=1] ~0.5 ~0.56 ~1.08
execute if score kelda/push_t ht_day matches 32 run execute positioned {{pos:anchor/cat-bench}} run playsound minecraft:block.wood.place neutral @a ~ ~ ~ 0.5 1.9
execute if score kelda/push_t ht_day matches 36 run execute positioned {{pos:anchor/cat-bench}} run tp @e[type=minecraft:item_display,tag=ht_given,limit=1] ~0.5 ~0.04 ~1.22
execute if score kelda/push_t ht_day matches 41 run execute positioned {{pos:anchor/cat-bench}} run playsound minecraft:entity.item.pickup neutral @a ~ ~ ~ 0.4 0.5
execute if score kelda/push_t ht_day matches 41 run kill @e[type=minecraft:item_display,tag=ht_given]
execute if score kelda/push_t ht_day matches 65 run execute if score kelda-wants ht_day matches 2 run scoreboard players add kelda-fallen ht_day 1
execute if score kelda/push_t ht_day matches 65 run execute if score kelda-wants ht_day matches 3 run scoreboard players set kelda-refused ht_day 1
execute if score kelda/push_t ht_day matches 65 run scoreboard players set kelda-bench ht_day 0
execute if score kelda/push_t ht_day matches ..65 run schedule function {{own:day/kelda/push_tick}} 1t
