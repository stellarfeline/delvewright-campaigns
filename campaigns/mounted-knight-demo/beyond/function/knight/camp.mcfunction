execute store result score #n kd if entity @e[tag=kd_camp]
execute if score #n kd matches 12 run return 0
kill @e[tag=kd_camp]
execute positioned {{pos:anchor/node-camp}} run summon minecraft:armor_stand ~-5 ~ ~3.5 {Tags:["kd_camp"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,DisabledSlots:4144959,Rotation:[-60f,0f],equipment:{}}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:interaction ~-5 ~ ~3.5 {Tags:["kd_camp","kd_set","kd_set_bare"],width:1.3f,height:2.2f,response:1b}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:text_display ~-5 ~2.3 ~3.5 {Tags:["kd_camp"],text:"No armour",billboard:"center"}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:armor_stand ~-5 ~ ~1.5 {Tags:["kd_camp"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,DisabledSlots:4144959,Rotation:[-80f,0f],equipment:{head:{id:"minecraft:iron_helmet",count:1},chest:{id:"minecraft:iron_chestplate",count:1},legs:{id:"minecraft:iron_leggings",count:1},feet:{id:"minecraft:iron_boots",count:1}}}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:interaction ~-5 ~ ~1.5 {Tags:["kd_camp","kd_set","kd_set_iron"],width:1.3f,height:2.2f,response:1b}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:text_display ~-5 ~2.3 ~1.5 {Tags:["kd_camp"],text:"Iron",billboard:"center"}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:armor_stand ~5 ~ ~1.5 {Tags:["kd_camp"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,DisabledSlots:4144959,Rotation:[80f,0f],equipment:{head:{id:"minecraft:diamond_helmet",count:1},chest:{id:"minecraft:diamond_chestplate",count:1},legs:{id:"minecraft:diamond_leggings",count:1},feet:{id:"minecraft:diamond_boots",count:1}}}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:interaction ~5 ~ ~1.5 {Tags:["kd_camp","kd_set","kd_set_diamond"],width:1.3f,height:2.2f,response:1b}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:text_display ~5 ~2.3 ~1.5 {Tags:["kd_camp"],text:"Diamond",billboard:"center"}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:armor_stand ~5 ~ ~3.5 {Tags:["kd_camp"],Invulnerable:1b,NoGravity:1b,ShowArms:1b,DisabledSlots:4144959,Rotation:[60f,0f],equipment:{head:{id:"minecraft:netherite_helmet",count:1},chest:{id:"minecraft:netherite_chestplate",count:1},legs:{id:"minecraft:netherite_leggings",count:1},feet:{id:"minecraft:netherite_boots",count:1}}}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:interaction ~5 ~ ~3.5 {Tags:["kd_camp","kd_set","kd_set_netherite"],width:1.3f,height:2.2f,response:1b}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:text_display ~5 ~2.3 ~3.5 {Tags:["kd_camp"],text:"Netherite",billboard:"center"}
