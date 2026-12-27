# Who is owed: the rush, and whoever the party ran past. How many are left, over everybody's screen, until none is.
scoreboard players set owe-rush-west ht_night 1
scoreboard players set owe-rush-east ht_night 1
scoreboard players set owe-rush-town ht_night 1
scoreboard players set owe-late-upstairs ht_night 0
scoreboard players set owe-late-cooper ht_night 0
scoreboard players set owe-late-netloft ht_night 0
scoreboard players set owe-late-eaves ht_night 0
scoreboard players set owe-late-road ht_night 0
scoreboard players set owe-late-road-high ht_night 0
scoreboard players set owe-late-nave ht_night 0
scoreboard players set owe-late-stair ht_night 0
scoreboard players set owe-late-gate ht_night 0
scoreboard players set owe-late-tower ht_night 0
scoreboard players set owe-late-yard ht_night 0
scoreboard players set owe-late-home ht_night 0
scoreboard players set owe-late-mud ht_night 0
execute if score {{score:state/up-upstairs}} matches 1.. run scoreboard players set owe-late-upstairs ht_night 1
execute if score {{score:state/up-cooper}} matches 1.. run scoreboard players set owe-late-cooper ht_night 1
execute if score {{score:state/up-netloft}} matches 1.. run scoreboard players set owe-late-netloft ht_night 1
execute if score {{score:state/up-eaves}} matches 1.. run scoreboard players set owe-late-eaves ht_night 1
execute if score {{score:state/up-road}} matches 1.. run scoreboard players set owe-late-road ht_night 1
execute if score {{score:state/up-road-high}} matches 1.. run scoreboard players set owe-late-road-high ht_night 1
execute if score {{score:state/up-nave}} matches 1.. run scoreboard players set owe-late-nave ht_night 1
execute if score {{score:state/up-stair}} matches 1.. run scoreboard players set owe-late-stair ht_night 1
execute if score {{score:state/up-gate}} matches 1.. run scoreboard players set owe-late-gate ht_night 1
execute if score {{score:state/up-tower}} matches 1.. run scoreboard players set owe-late-tower ht_night 1
execute if score {{score:state/up-yard}} matches 1.. run scoreboard players set owe-late-yard ht_night 1
execute if score {{score:state/up-home}} matches 1.. run scoreboard players set owe-late-home ht_night 1
execute if score {{score:state/up-mud}} matches 1.. run scoreboard players set owe-late-mud ht_night 1
bossbar add hometide:left ""
bossbar set hometide:left color red
bossbar set hometide:left max 40
scoreboard players set rush ht_night 1
scoreboard players set age ht_night 36
scoreboard players set next ht_night 0
scoreboard players set came ht_night 0
schedule function {{own:night/rush_count}} 10t
