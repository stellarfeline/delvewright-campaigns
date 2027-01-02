execute store result score #n cs if entity @e[tag=cs_camp]
execute if score #n cs matches 7 run return 0
kill @e[tag=cs_camp]
execute positioned {{pos:anchor/node-camp}} run summon minecraft:text_display ~4.032 ~2.75 ~6.85 {Tags:["cs_camp"],billboard:"center",background:-1442840576,text:{text:"你的打法  YOUR SWORD",color:"gold",bold:true},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.75f,0.75f,0.75f],right_rotation:[0f,0f,0f,1f]}}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:block_display ~3.6 ~0 ~6 {Tags:["cs_camp","cs_lamp_mode_0"],block_state:{Name:"minecraft:smooth_stone"},transformation:{translation:[-0.45f,0f,-0.45f],left_rotation:[0f,0f,0f,1f],scale:[0.9f,0.9f,0.9f],right_rotation:[0f,0f,0f,1f]}}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:interaction ~3.6 ~0 ~6 {Tags:["cs_camp","cs_choice","cs_mode_0"],width:1.0f,height:1.5f,response:1b}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:text_display ~3.6 ~1.1 ~6 {Tags:["cs_camp"],billboard:"center",background:1610612736,text:"重剑士\nthe weighty fighter",line_width:240,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.6f,0.6f,0.6f],right_rotation:[0f,0f,0f,1f]}}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:block_display ~3.6 ~0 ~7.7 {Tags:["cs_camp","cs_lamp_mode_1"],block_state:{Name:"minecraft:smooth_stone"},transformation:{translation:[-0.45f,0f,-0.45f],left_rotation:[0f,0f,0f,1f],scale:[0.9f,0.9f,0.9f],right_rotation:[0f,0f,0f,1f]}}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:interaction ~3.6 ~0 ~7.7 {Tags:["cs_camp","cs_choice","cs_mode_1"],width:1.0f,height:1.5f,response:1b}
execute positioned {{pos:anchor/node-camp}} run summon minecraft:text_display ~3.6 ~1.1 ~7.7 {Tags:["cs_camp"],billboard:"center",background:1610612736,text:"原版的剑\nthe game's own sword",line_width:240,transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.6f,0.6f,0.6f],right_rotation:[0f,0f,0f,1f]}}
execute as @e[type=minecraft:block_display,tag=cs_lamp_mode_0] run data modify entity @s block_state.Name set value "minecraft:verdant_froglight"
