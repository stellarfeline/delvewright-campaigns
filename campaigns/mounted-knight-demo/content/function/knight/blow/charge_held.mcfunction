scoreboard players set @s kd_wound 5
scoreboard players add #held kd 1
execute at @s run playsound minecraft:item.shield.block player @a ~ ~1 ~ 1 0.7
execute at @s rotated ~ 0 run particle minecraft:crit ^ ^1.2 ^0.6 0.2 0.3 0.2 0.3 12
