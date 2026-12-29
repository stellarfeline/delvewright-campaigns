scoreboard players set blow ht_night 3
scoreboard players set jaws ht_night 0
scoreboard players add turns ht_night 1
scoreboard players set turns ht_night 0
scoreboard players set brace ht_night 1
# From here on it neither walks nor turns.
execute rotated ~ 0 run tp @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] ~ ~ ~ ~ ~
