scoreboard players set last ht_night 4
scoreboard players set blow ht_night 0
scoreboard players set jaws ht_night -46
scoreboard players set brace ht_night 0
scoreboard players set after ht_night 7
scoreboard players set sea ht_night 0
execute at @s run playsound minecraft:item.trident.riptide_3 hostile @a ~ ~ ~ 2 0.6
execute rotated ~ 0 positioned ^ ^ ^4 run tp @e[type=minecraft:marker,tag=ht_guest_wave,limit=1] ~ ~ ~ ~ ~
scoreboard players set wave ht_night 1
