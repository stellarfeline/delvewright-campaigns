# These are sent: owed still, until they are seen to stand.
execute if score owe-late-nave ht_night matches 1 run scoreboard players set owe-late-nave ht_night 2
execute if score owe-late-stair ht_night matches 1 run scoreboard players set owe-late-stair ht_night 2
execute if score owe-late-mud ht_night matches 1 run scoreboard players set owe-late-mud ht_night 2
scoreboard players set came ht_night 1
