# As whoever pressed the grindstone or its treadle: a blade goes on, or comes off. One ground too long lies there, and is begun again.
execute if score on ht_day matches 1 run return run function {{own:day/whet/off}}
execute if score on ht_day matches 2 run return run function {{own:day/whet/start}}
# None given out yet: here they are.
execute unless score blade-1 ht_day matches 1.. run function {{own:day/whet/out}}
execute if score blade-1 ht_day matches 1 if items entity @s weapon.mainhand minecraft:copper_spear run return run function {{own:day/whet/on_1}}
execute if score blade-2 ht_day matches 1 if items entity @s weapon.mainhand minecraft:copper_axe run return run function {{own:day/whet/on_2}}
execute if score blade-3 ht_day matches 1 if items entity @s weapon.mainhand minecraft:copper_sword run return run function {{own:day/whet/on_3}}
execute if score blade-4 ht_day matches 1 if items entity @s weapon.mainhand minecraft:copper_hoe run return run function {{own:day/whet/on_4}}
execute if score blade-1 ht_day matches 1 if items entity @s container.* minecraft:copper_spear run return run function {{own:day/whet/on_1}}
execute if score blade-2 ht_day matches 1 if items entity @s container.* minecraft:copper_axe run return run function {{own:day/whet/on_2}}
execute if score blade-3 ht_day matches 1 if items entity @s container.* minecraft:copper_sword run return run function {{own:day/whet/on_3}}
execute if score blade-4 ht_day matches 1 if items entity @s container.* minecraft:copper_hoe run return run function {{own:day/whet/on_4}}
execute if score blade-1 ht_day matches 1 if items entity @s weapon.offhand minecraft:copper_spear run return run function {{own:day/whet/on_1}}
execute if score blade-2 ht_day matches 1 if items entity @s weapon.offhand minecraft:copper_axe run return run function {{own:day/whet/on_2}}
execute if score blade-3 ht_day matches 1 if items entity @s weapon.offhand minecraft:copper_sword run return run function {{own:day/whet/on_3}}
execute if score blade-4 ht_day matches 1 if items entity @s weapon.offhand minecraft:copper_hoe run return run function {{own:day/whet/on_4}}
execute positioned {{pos:anchor/forge-anvil}} run function {{own:tell/whet_none}}
