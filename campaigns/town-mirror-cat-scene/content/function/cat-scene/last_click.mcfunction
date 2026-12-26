execute positioned {{pos:anchor/base}} run summon minecraft:interaction ~ ~ ~ {width:1.1f,height:1.0f,response:1b,Tags:["mcs","mcs_click","mcs_click1"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:interaction,tag=mcs_click1,limit=1] ~-6 ~ ~-2.1 0 0
scoreboard players set clicks mcs 100
scoreboard players set rest mcs 0
scoreboard players set purr mcs 0
function {{own:cat-scene/listen}}
