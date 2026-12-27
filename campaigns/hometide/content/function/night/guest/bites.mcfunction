scoreboard players set jaws ht_night -44
scoreboard players set still ht_night 0
function {{own:night/guest/mouth_shut}}
execute at @s run playsound minecraft:entity.evoker_fangs.attack hostile @a ~ ~ ~ 1.6 0.5
