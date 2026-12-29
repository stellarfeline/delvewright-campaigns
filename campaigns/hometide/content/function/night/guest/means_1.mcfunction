scoreboard players set blow ht_night 1
scoreboard players set jaws ht_night 0
scoreboard players add turns ht_night 1
scoreboard players set brace ht_night 2
# From here on it neither walks nor turns.
execute rotated ~ 0 run tp @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] ~ ~ ~ ~ ~
function {{own:night/guest/mouth_open}}
