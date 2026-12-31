scoreboard players add #loose kd 1
execute if score #loose kd matches 18..30 as @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.35 ~11 0
execute if score #loose kd matches 31..95 as @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.6
execute if score #loose kd matches 18..95 run data modify entity @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] Motion set value [0.0d,0.0d,0.0d]
execute if score #loose kd matches 20 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 25 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 30 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 35 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 40 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 45 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 50 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 55 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 60 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 65 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 70 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 75 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 80 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 85 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 90 at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~ ~ 1.2 1.1
execute if score #loose kd matches 96.. at @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] run particle minecraft:poof ~ ~1 ~ 0.6 0.6 0.6 0.02 30
execute if score #loose kd matches 96.. run execute positioned {{pos:anchor/node-field}} run tp @e[tag=kd_horse,type=!minecraft:player] ~ ~-30 ~
execute if score #loose kd matches 96.. run scoreboard players set #loose kd 0
