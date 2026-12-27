# As far before it as its mouth reaches, and not behind it.
execute rotated ~ 0 positioned ^ ^1 ^2.3 as @a[distance=..2.7,gamemode=adventure] at @s run function {{own:night/guest/bitten}}
scoreboard players set jaws ht_night -44
function {{own:night/guest/mouth_shut}}
execute at @s run playsound minecraft:entity.evoker_fangs.attack hostile @a ~ ~ ~ 1.6 0.5
