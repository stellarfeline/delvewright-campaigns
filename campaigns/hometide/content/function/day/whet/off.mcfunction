# As whoever takes it off: dull if it has not sung, sharp if it has.
scoreboard players set on ht_day 0
kill @e[type=minecraft:item_display,tag=ht_onstone]
execute if score blade-1 ht_day matches 2 run function {{own:day/whet/lift_1}}
execute if score blade-2 ht_day matches 2 run function {{own:day/whet/lift_2}}
execute if score blade-3 ht_day matches 2 run function {{own:day/whet/lift_3}}
execute if score blade-4 ht_day matches 2 run function {{own:day/whet/lift_4}}
execute unless score heat ht_day matches 40.. positioned {{pos:anchor/forge-anvil}} run function {{own:tell/whet_soon}}
execute unless score heat ht_day matches 40.. run return 0
scoreboard players add blades ht_day 1
execute positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.anvil.use block @a ~ ~ ~ 0.5 1.8
execute if score blades ht_day matches 1 positioned {{pos:anchor/forge-anvil}} run function {{own:tell/whet_edge_1}}
execute if score blades ht_day matches 2 positioned {{pos:anchor/forge-anvil}} run function {{own:tell/whet_edge_2}}
execute if score blades ht_day matches 3 positioned {{pos:anchor/forge-anvil}} run function {{own:tell/whet_edge_3}}
execute if score blades ht_day matches 4 positioned {{pos:anchor/forge-anvil}} run function {{own:tell/whet_edge_4}}
