execute positioned {{pos:anchor/base}} run summon minecraft:interaction ~ ~ ~ {width:1.1f,height:1.0f,response:1b,Tags:["mcs","mcs_click"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:interaction,tag=mcs_click,limit=1] ~-6 ~-0.1 ~-1.9 0 0
scoreboard players set clicks mcs 100
scoreboard players set rest mcs 0
scoreboard players set purr mcs 0
function {{own:listen}}
