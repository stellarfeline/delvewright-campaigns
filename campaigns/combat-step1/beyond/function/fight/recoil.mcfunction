execute at @e[type=minecraft:marker,tag=cs_dummy,limit=1] facing entity @a[tag=cs_me,limit=1] feet run rotate @e[type=minecraft:marker,tag=cs_dummy,limit=1] ~ 0
scoreboard players set #dt cs 0
scoreboard players operation #dstop cs = #stop cs
scoreboard players operation #dside cs = #from_right cs
execute at @s run playsound minecraft:entity.player.attack.strong player @a ~ ~1 ~ 1.2 0.8
execute at @s run playsound minecraft:block.grass.break player @a ~ ~1 ~ 1.6 0.6
execute at @s run playsound minecraft:block.wood.hit player @a ~ ~1 ~ 1.4 0.7
execute at @s run particle minecraft:block{block_state:"minecraft:hay_block"} ~ ~1.2 ~ 0.25 0.3 0.25 0.1 22
execute at @s run particle minecraft:crit ~ ~1.3 ~ 0.2 0.3 0.2 0.5 10
execute at @s rotated ~ 0 positioned ~ ~2.35 ~ run summon minecraft:text_display ~ ~ ~ {Tags:["cs_number"],billboard:"center",teleport_duration:2,see_through:1b,background:0,brightness:{sky:15,block:15},text:{score:{name:"#before",objective:"cs"},color:"yellow",bold:true},transformation:{translation:[0f,0f,0f],left_rotation:[0f,0f,0f,1f],scale:[1.7f,1.7f,1.7f],right_rotation:[0f,0f,0f,1f]}}
scoreboard players operation #shown cs = #before cs
