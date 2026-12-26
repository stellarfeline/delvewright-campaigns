execute positioned {{pos:anchor/base}} run summon minecraft:interaction ~ ~ ~ {width:1.1f,height:1.0f,response:1b,Tags:["mcs","mcs_click"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:interaction,tag=mcs_click,limit=1] ~-1 ~ ~1 0 0
