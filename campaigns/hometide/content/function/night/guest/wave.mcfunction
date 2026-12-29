execute as @e[type=minecraft:marker,tag=ht_guest_wave,limit=1] at @s run function {{own:night/guest/runs_on}}
execute if score wave ht_night matches 1.. run scoreboard players add wave ht_night 1
execute if score wave ht_night matches 23.. run scoreboard players set wave ht_night 0
