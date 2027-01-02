execute at @e[type=minecraft:marker,tag=cs_post,limit=1] facing entity @a[tag=cs_live,distance=..11,limit=1,sort=nearest] feet run tp @e[type=minecraft:marker,tag=cs_aim,limit=1] ~ ~ ~ ~ 0
execute store result score #off cs run data get entity @e[type=minecraft:marker,tag=cs_aim,limit=1] Rotation[0] 10
execute store result score #yaw cs run data get entity @e[type=minecraft:marker,tag=cs_post,limit=1] Rotation[0] 10
scoreboard players operation #off cs -= #yaw cs
scoreboard players add #off cs 5400
scoreboard players operation #off cs %= #3600 cs
scoreboard players remove #off cs 1800
execute if score #off cs matches -90..90 rotated as @e[type=minecraft:marker,tag=cs_aim,limit=1] run return run rotate @e[type=minecraft:marker,tag=cs_post,limit=1] ~ 0
execute if score #off cs matches 1.. rotated as @e[type=minecraft:marker,tag=cs_post,limit=1] run return run rotate @e[type=minecraft:marker,tag=cs_post,limit=1] ~9 0
execute rotated as @e[type=minecraft:marker,tag=cs_post,limit=1] run rotate @e[type=minecraft:marker,tag=cs_post,limit=1] ~-9 0
