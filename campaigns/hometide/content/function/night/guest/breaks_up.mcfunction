# Against a wall.
scoreboard players set wave ht_night 0
particle minecraft:splash ~ ~1 ~ 1.2 1 1.2 0.3 120 force
execute at @s run playsound minecraft:entity.generic.splash hostile @a ~ ~ ~ 1 0.8
