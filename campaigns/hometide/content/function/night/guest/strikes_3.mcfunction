scoreboard players set last ht_night 3
scoreboard players set blow ht_night 0
scoreboard players set jaws ht_night -44
scoreboard players set brace ht_night 0
scoreboard players set after ht_night 7
scoreboard players set still ht_night 0
execute rotated ~ 0 positioned ^0 ^1 ^0 as @a[distance=..4.5,gamemode=adventure] run scoreboard players set @s ht_bitten 2
execute at @s run playsound minecraft:entity.generic.explode hostile @a ~ ~ ~ 1.8 0.6
particle minecraft:dust_plume ~ ~0.3 ~ 2.6 0.2 2.6 0.05 80 force
tp @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] ~ ~ ~
scoreboard players set ring ht_night 1
