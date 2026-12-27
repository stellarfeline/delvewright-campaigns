scoreboard players set held ht_night 5
scoreboard players set hold ht_night 40
scoreboard players set lost ht_night 0
particle minecraft:end_rod ~ ~5 ~ 2.5 2.5 2.5 0.02 60 force
execute at @s run playsound minecraft:block.beacon.ambient hostile @a ~ ~ ~ 2 1.6
scoreboard players set glare ht_night 1
schedule function {{own:night/guest/glare_ends}} 10t
