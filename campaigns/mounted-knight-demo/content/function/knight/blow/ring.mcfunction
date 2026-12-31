tag @s add kd_hit
scoreboard players add #hits kd 1
scoreboard players set @s kd_wound 6
execute at @s run playsound minecraft:entity.player.attack.strong hostile @a ~ ~1 ~ 1 0.8
execute at @s run particle minecraft:crit ~ ~0.8 ~ 0.3 0.3 0.3 0.4 6
