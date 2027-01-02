execute positioned ~ ~1.25 ~ run summon minecraft:item_display ~ ~ ~ {Tags:["cs_arc","cs_new"],item:{id:"minecraft:paper",count:1,components:{"minecraft:item_model":"combat-step2:arc_big_0"}},item_display:"none",brightness:{sky:15,block:15},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0.4384f,0.8988f],scale:[6.8f,6.8f,6.8f],right_rotation:[0f,0f,0f,1f]}}
rotate @e[type=minecraft:item_display,tag=cs_new,limit=1] ~ ~
scoreboard players set @e[type=minecraft:item_display,tag=cs_new] cs 0
tag @e[tag=cs_new] remove cs_new
