execute positioned {{pos:anchor/table}} run summon minecraft:interaction ~ ~ ~ {width:0.9f,height:1.0f,response:1b,Tags:["ht_day","ht_day_kelda-box","ht_day_kelda-box0","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:interaction,tag=ht_day_kelda-box0,limit=1] ~-4 ~ ~-2.15 0 0
scoreboard players set kelda-clicks ht_day 100
scoreboard players set kelda-rest ht_day 0
scoreboard players set kelda-purr ht_day 0
scoreboard players set kelda-left ht_day 600
scoreboard players set kelda-listens ht_day 1
function {{own:day/breakfast/listen}}
execute as @a positioned {{pos:anchor/table}} anchored eyes run rotate @s facing ~-4 ~0.45 ~-2.15
