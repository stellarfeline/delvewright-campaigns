# Everybody at the table goes up with it.
execute at @e[type=minecraft:mannequin,tag=ht_day] run particle minecraft:flame ~ ~0.8 ~ 0.3 0.5 0.3 0.05 40
execute at @e[type=minecraft:mannequin,tag=ht_day] run particle minecraft:large_smoke ~ ~0.8 ~ 0.3 0.5 0.3 0.02 16
execute at @e[type=minecraft:mannequin,tag=ht_day] run playsound minecraft:entity.zombie.death hostile @a ~ ~ ~ 0.8 0.6
function {{own:day/strike}}
