# As the body, where it stands.
scoreboard players add gait ht_night 0
scoreboard players add held ht_night 0
function {{own:night/guest/jaws}}
scoreboard players add mild ht_night 1
execute if score mild ht_night matches 3.. run scoreboard players set mild ht_night 1
execute if score coats ht_night matches 3 run particle minecraft:falling_water ~ ~5 ~ 2.4 2 2.4 0 8
execute if score held ht_night matches 1 rotated ~ -24 positioned ~ ~0.2 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score held ht_night matches 2 if score hold ht_night matches 14.. rotated ~ -76 positioned ~ ~2.6 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score held ht_night matches 2 unless score hold ht_night matches 14.. rotated ~ -30 positioned ~ ~0.6 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score held ht_night matches 3 if score gait ht_night matches ..5 rotated ~ 34 positioned ~ ~0.4 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score held ht_night matches 3 unless score gait ht_night matches ..5 rotated ~ 26 positioned ~ ~0.4 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score held ht_night matches 4 rotated ~ -14 positioned ~ ~0 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score held ht_night matches 5 rotated ~16 6 positioned ~ ~0 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute unless score held ht_night matches 0 run return 0
execute unless score blow ht_night matches 0 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run return run function {{own:night/guest/winds_up}}
execute if score after ht_night matches 1.. rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run return run function {{own:night/guest/follows}}
execute if score gait ht_night matches 1 rotated ~ -2 positioned ~ ~0 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score gait ht_night matches 2 rotated ~4 -1 positioned ~ ~0.25 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score gait ht_night matches 3 rotated ~6 1 positioned ~ ~0.45 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score gait ht_night matches 4 rotated ~4 2 positioned ~ ~0.25 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score gait ht_night matches 5 rotated ~ 2 positioned ~ ~0 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score gait ht_night matches 6 rotated ~-4 1 positioned ~ ~0.25 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score gait ht_night matches 7 rotated ~-6 -1 positioned ~ ~0.45 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score gait ht_night matches 8 rotated ~-4 -2 positioned ~ ~0.25 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score gait ht_night matches 9 rotated ~-2 -2 positioned ~ ~0.1 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute if score gait ht_night matches 10 rotated ~ -2 positioned ~ ~0 ~ run tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
