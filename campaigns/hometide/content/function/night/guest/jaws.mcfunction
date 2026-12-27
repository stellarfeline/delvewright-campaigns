# Its mouth opens, and SNAP ticks later it shuts on whoever is still before it. Nothing else it does takes any health: `mild`.
execute if score hold ht_night matches 1.. if score jaws ht_night matches 1.. run function {{own:night/guest/mouth_shut}}
execute if score hold ht_night matches 1.. run return run scoreboard players set jaws ht_night 0
execute if score jaws ht_night matches ..-1 run return run scoreboard players add jaws ht_night 2
execute if score jaws ht_night matches 1.. unless entity @a[distance=..8,gamemode=adventure] run function {{own:night/guest/mouth_shut}}
execute unless entity @a[distance=..8,gamemode=adventure] run return run scoreboard players set jaws ht_night 0
scoreboard players add jaws ht_night 2
execute if score jaws ht_night matches 2 run function {{own:night/guest/mouth_open}}
execute if score jaws ht_night matches 2 run execute at @s run playsound minecraft:entity.ravager.roar hostile @a ~ ~ ~ 1.6 0.5
execute if score jaws ht_night matches 20.. run function {{own:night/guest/bites}}
