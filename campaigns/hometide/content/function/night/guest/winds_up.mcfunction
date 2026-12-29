scoreboard players add jaws ht_night 0
execute if score blow ht_night matches 1 if score jaws ht_night matches 0..8 rotated ~ -8 positioned ~ ~0.2 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score blow ht_night matches 1 if score jaws ht_night matches 9.. rotated ~ -16 positioned ~ ~0.5 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score blow ht_night matches 2 if score jaws ht_night matches 0..10 rotated ~-14 0 positioned ~ ~0 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score blow ht_night matches 2 if score jaws ht_night matches 11.. rotated ~-38 2 positioned ~ ~0.2 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score blow ht_night matches 3 if score jaws ht_night matches 0..10 rotated ~ -12 positioned ~ ~0.8 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score blow ht_night matches 3 if score jaws ht_night matches 11..20 rotated ~ -24 positioned ~ ~1.8 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score blow ht_night matches 3 if score jaws ht_night matches 21.. rotated ~ -32 positioned ~ ~2.8 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score blow ht_night matches 4 if score jaws ht_night matches 0..12 rotated ~ 12 positioned ~ ~0 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score blow ht_night matches 4 if score jaws ht_night matches 13.. rotated ~ 24 positioned ~ ~0.4 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
