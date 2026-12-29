scoreboard players set last ht_night 2
scoreboard players set blow ht_night 0
scoreboard players set jaws ht_night -30
scoreboard players set brace ht_night 0
scoreboard players set after ht_night 7
scoreboard players set still ht_night 0
execute rotated ~ 0 positioned ^-4.4 ^1 ^-1 as @a[distance=..3,gamemode=adventure] run scoreboard players set @s ht_bitten 2
execute rotated ~ 0 positioned ^4.4 ^1 ^-1 as @a[distance=..3,gamemode=adventure] run scoreboard players set @s ht_bitten 2
execute rotated ~ 0 positioned ^-4.2 ^1 ^-5.5 as @a[distance=..3.3,gamemode=adventure] run scoreboard players set @s ht_bitten 2
execute rotated ~ 0 positioned ^4.2 ^1 ^-5.5 as @a[distance=..3.3,gamemode=adventure] run scoreboard players set @s ht_bitten 2
execute rotated ~ 0 positioned ^0 ^1 ^-9 as @a[distance=..3.3,gamemode=adventure] run scoreboard players set @s ht_bitten 2
execute at @s run playsound minecraft:entity.player.attack.sweep hostile @a ~ ~ ~ 2 0.5
execute at @s run playsound minecraft:entity.generic.splash hostile @a ~ ~ ~ 1.6 0.7
execute rotated ~ 0 positioned ^-4.4 ^1 ^-1 run particle minecraft:splash ~ ~ ~ 1.5 0.5 1.5 0.3 90 force
execute rotated ~ 0 positioned ^4.4 ^1 ^-1 run particle minecraft:splash ~ ~ ~ 1.5 0.5 1.5 0.3 90 force
execute rotated ~ 0 positioned ^-4.2 ^1 ^-5.5 run particle minecraft:splash ~ ~ ~ 1.65 0.5 1.65 0.3 90 force
execute rotated ~ 0 positioned ^4.2 ^1 ^-5.5 run particle minecraft:splash ~ ~ ~ 1.65 0.5 1.65 0.3 90 force
execute rotated ~ 0 positioned ^0 ^1 ^-9 run particle minecraft:splash ~ ~ ~ 1.65 0.5 1.65 0.3 90 force
