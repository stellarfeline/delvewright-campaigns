# What it wears breaks over everybody.
execute as @a at @s run particle minecraft:splash ~ ~1.2 ~ 1.6 1.2 1.6 0.2 260 force
execute as @a at @s run playsound minecraft:entity.generic.splash record @s ~ ~ ~ 1.0 0.5
execute as @a at @s run playsound minecraft:ambient.underwater.enter record @s ~ ~ ~ 1.0 0.6
