execute positioned {{pos:anchor/base}} run summon minecraft:interaction ~ ~ ~ {width:1.1f,height:1.0f,response:1b,Tags:["mcs","mcs_click","mcs_click1"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:interaction,tag=mcs_click1,limit=1] ~0.5 ~ ~0.55 0 0
execute positioned {{pos:anchor/base}} run summon minecraft:interaction ~ ~ ~ {width:0.7f,height:1.0f,response:1b,Tags:["mcs","mcs_click","mcs_click2"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:interaction,tag=mcs_click2,limit=1] ~-1.6 ~ ~0.65 0 0
