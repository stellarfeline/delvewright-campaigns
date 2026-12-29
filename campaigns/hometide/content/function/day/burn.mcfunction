# Everybody at the table goes up with it.
execute at @e[type=minecraft:mannequin,tag=ht_day,limit=16] run particle minecraft:flame ~ ~0.8 ~ 0.3 0.5 0.3 0.05 40
execute at @e[type=minecraft:mannequin,tag=ht_day,limit=16] run particle minecraft:large_smoke ~ ~0.8 ~ 0.3 0.5 0.3 0.02 16
execute at @e[type=minecraft:mannequin,tag=ht_day,limit=16] run playsound minecraft:entity.zombie.death hostile @a ~ ~ ~ 0.8 0.6
# And these are seen to fall.
kill @e[type=!minecraft:player,tag=ht_day]
