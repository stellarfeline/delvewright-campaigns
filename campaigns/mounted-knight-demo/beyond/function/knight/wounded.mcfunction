execute as @e[tag=kd_flesh,type=!minecraft:player] run data modify entity @s Health set value 1024f
execute if score #state kd matches 0 unless entity @a[tag=kd_live] run return 0
scoreboard players operation #hp kd -= #wound kd
scoreboard players set #early kd 1
execute if score #thrown kd matches 0 if score #hp kd matches ..1199 run scoreboard players set #hp kd 1200
execute store result bossbar mounted-knight-demo:knight value run scoreboard players get #hp kd
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.iron_golem.hurt hostile @a ~ ~1 ~ 0.9 1.5
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:block.anvil.hit hostile @a ~ ~1 ~ 0.25 1.6
execute at @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] run particle minecraft:crit ~ ~1.56 ~ 0.4 0.6 0.4 0.4 14
execute if score #thrown kd matches 0 if score #hp kd matches ..1200 run return run function {{own:knight/unhorse}}
execute if score #hp kd matches ..0 run function {{own:knight/go/dead}}
