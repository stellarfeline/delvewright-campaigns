scoreboard players set on ht_day 0
execute if score heat ht_day matches 1..39 positioned {{pos:anchor/forge-anvil}} run function {{own:tell/whet_soon}}
execute if score heat ht_day matches 1..39 run return 0
scoreboard players add blades ht_day 1
execute positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.anvil.use block @a ~ ~ ~ 0.5 1.8
execute if score blades ht_day matches 1 positioned {{pos:anchor/forge-anvil}} run function {{own:tell/whet_edge_1}}
execute if score blades ht_day matches 2 positioned {{pos:anchor/forge-anvil}} run function {{own:tell/whet_edge_2}}
execute if score blades ht_day matches 3 positioned {{pos:anchor/forge-anvil}} run function {{own:tell/whet_edge_3}}
execute if score blades ht_day matches 4 positioned {{pos:anchor/forge-anvil}} run function {{own:tell/whet_edge_4}}
