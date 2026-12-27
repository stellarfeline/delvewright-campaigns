execute at @e[type=minecraft:block_display,tag=ht_guest,limit=1] run particle minecraft:splash ~ ~1 ~ 3.5 1.5 3.5 0.3 700 force
execute at @e[type=minecraft:block_display,tag=ht_guest,limit=1] run playsound minecraft:entity.generic.splash hostile @a ~ ~ ~ 2 0.5
function {{own:night/guest/gone}}
