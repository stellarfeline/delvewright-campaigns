scoreboard players set last ht_night 1
scoreboard players set blow ht_night 0
scoreboard players set jaws ht_night -30
scoreboard players set brace ht_night 0
scoreboard players set after ht_night 7
scoreboard players set still ht_night 0
execute rotated ~ 0 positioned ^0 ^1 ^1.5 as @a[distance=..2.6,gamemode=adventure] run scoreboard players set @s ht_bitten 1
execute rotated ~ 0 positioned ^-2.6 ^1 ^2.2 as @a[distance=..2.4,gamemode=adventure] run scoreboard players set @s ht_bitten 1
execute rotated ~ 0 positioned ^2.6 ^1 ^2.2 as @a[distance=..2.4,gamemode=adventure] run scoreboard players set @s ht_bitten 1
execute rotated ~ 0 positioned ^-1.3 ^1 ^4 as @a[distance=..2.2,gamemode=adventure] run scoreboard players set @s ht_bitten 1
execute rotated ~ 0 positioned ^1.3 ^1 ^4 as @a[distance=..2.2,gamemode=adventure] run scoreboard players set @s ht_bitten 1
function {{own:night/guest/mouth_shut}}
execute at @s run playsound minecraft:entity.evoker_fangs.attack hostile @a ~ ~ ~ 1.8 0.5
