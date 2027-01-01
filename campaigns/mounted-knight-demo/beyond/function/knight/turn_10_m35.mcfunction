execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] facing entity @a[tag=kd_prey,limit=1] feet run tp @e[type=minecraft:marker,tag=kd_aim,limit=1,sort=arbitrary] ~ ~ ~ ~-35 0
execute store result score #off kd run data get entity @e[type=minecraft:marker,tag=kd_aim,limit=1,sort=arbitrary] Rotation[0] 10
execute store result score #yaw kd run data get entity @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] Rotation[0] 10
scoreboard players operation #off kd -= #yaw kd
scoreboard players add #off kd 5400
scoreboard players operation #off kd %= #3600 kd
scoreboard players remove #off kd 1800
execute if score #off kd matches -100..100 rotated as @e[type=minecraft:marker,tag=kd_aim,limit=1,sort=arbitrary] run return run rotate @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] ~ 0
execute if score #off kd matches 1.. rotated as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run return run rotate @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] ~10 0
execute rotated as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run rotate @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] ~-10 0
