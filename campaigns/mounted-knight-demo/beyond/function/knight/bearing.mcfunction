execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] facing entity @a[tag=kd_prey,limit=1] feet run tp @e[type=minecraft:marker,tag=kd_aim,limit=1,sort=arbitrary] ~ ~ ~ ~ 0
execute store result score #side kd run data get entity @e[type=minecraft:marker,tag=kd_aim,limit=1,sort=arbitrary] Rotation[0] 10
execute store result score #yaw kd run data get entity @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] Rotation[0] 10
scoreboard players operation #side kd -= #yaw kd
scoreboard players add #side kd 5400
scoreboard players operation #side kd %= #3600 kd
scoreboard players remove #side kd 1800
