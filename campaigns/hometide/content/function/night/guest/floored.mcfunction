execute if score held ht_night matches 2 run return 0
scoreboard players set held ht_night 2
scoreboard players set hold ht_night 84
scoreboard players set lost ht_night 0
execute at @s run playsound minecraft:entity.warden.attack_impact hostile @a ~ ~ ~ 2 0.5
particle minecraft:dust_plume ~ ~0.5 ~ 2.5 0.3 2.5 0.02 60 force
