# Every two seconds of the day while they are out; one that turns up after they were handed back goes too.
execute if score {{score:flag/feast-begun}} matches 1 run return 0
execute if score blade-1 ht_day matches 1 run function {{own:day/whet/look_1}}
execute if score blade-1 ht_day matches 3 run function {{own:day/whet/look_1}}
execute if score blade-2 ht_day matches 1 run function {{own:day/whet/look_2}}
execute if score blade-2 ht_day matches 3 run function {{own:day/whet/look_2}}
execute if score blade-3 ht_day matches 1 run function {{own:day/whet/look_3}}
execute if score blade-3 ht_day matches 3 run function {{own:day/whet/look_3}}
execute if score blade-4 ht_day matches 1 run function {{own:day/whet/look_4}}
execute if score blade-4 ht_day matches 3 run function {{own:day/whet/look_4}}
execute if score blade-1 ht_day matches 4 run clear @a minecraft:copper_spear
execute if score blade-2 ht_day matches 4 run clear @a minecraft:copper_axe
execute if score blade-3 ht_day matches 4 run clear @a minecraft:copper_sword
execute if score blade-4 ht_day matches 4 run clear @a minecraft:copper_hoe
schedule function {{own:day/whet/kept}} 40t
