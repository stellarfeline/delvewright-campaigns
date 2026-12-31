tag @s add kd_hit
execute if score @s kd_guard matches 1 at @s rotated ~ 0 positioned ^ ^ ^64 if entity @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary,distance=..64] run return run function {{own:knight/blow/sweep_held}}
scoreboard players add #hits kd 1
scoreboard players set @s kd_wound 6
execute at @s run playsound minecraft:entity.player.attack.strong hostile @a ~ ~1 ~ 1 0.8
execute at @s run particle minecraft:damage_indicator ~ ~1 ~ 0.2 0.3 0.2 0.1 3
