scoreboard players set dish-3 ht_night 0
scoreboard players set eaten-3 ht_night 1
scoreboard players set held ht_night 3
scoreboard players set hold ht_night 180
scoreboard players set lost ht_night 0
execute at @s run playsound minecraft:entity.strider.eat hostile @a ~ ~ ~ 2 0.5
title @a[distance=..48] actionbar "It bends down to the plate."
schedule function {{own:night/guest/licks_3}} 180t
