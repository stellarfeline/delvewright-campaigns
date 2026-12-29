clear @s minecraft:copper_sword
scoreboard players set blade-3 ht_day 2
execute positioned {{pos:anchor/forge-anvil}} run summon minecraft:item_display ~ ~1 ~ {Tags:["ht_onstone"],item:{id:"minecraft:iron_sword"},item_display:"fixed",transformation:{translation:[0f,0.1f,0f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[0.9f,0.9f,0.9f]}}
function {{own:day/whet/start}}
