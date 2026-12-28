# Who is owed: the rush; whoever the party ran past is added after it (ran_past_*), unless somebody of the party is near enough to see them. How many are left, over everybody's screen, until none is.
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
scoreboard players set near-upstairs ht_night 0
scoreboard players set near-cooper ht_night 0
scoreboard players set near-netloft ht_night 0
scoreboard players set near-eaves ht_night 0
scoreboard players set near-road ht_night 0
scoreboard players set near-road-high ht_night 0
scoreboard players set near-nave ht_night 0
scoreboard players set near-stair ht_night 0
scoreboard players set near-gate ht_night 0
scoreboard players set near-tower ht_night 0
scoreboard players set near-yard ht_night 0
scoreboard players set near-home ht_night 0
scoreboard players set near-mud ht_night 0
execute as {{body:wave/upstairs}} at @s if entity @a[distance=..40,gamemode=adventure] run scoreboard players set near-upstairs ht_night 1
execute as {{body:wave/cooper}} at @s if entity @a[distance=..40,gamemode=adventure] run scoreboard players set near-cooper ht_night 1
execute as {{body:wave/netloft}} at @s if entity @a[distance=..40,gamemode=adventure] run scoreboard players set near-netloft ht_night 1
execute as {{body:wave/eaves}} at @s if entity @a[distance=..64,gamemode=adventure] run scoreboard players set near-eaves ht_night 1
execute as {{body:wave/road}} at @s if entity @a[distance=..64,gamemode=adventure] run scoreboard players set near-road ht_night 1
execute as {{body:wave/road-high}} at @s if entity @a[distance=..64,gamemode=adventure] run scoreboard players set near-road-high ht_night 1
execute as {{body:wave/nave}} at @s if entity @a[distance=..64,gamemode=adventure] run scoreboard players set near-nave ht_night 1
execute as {{body:wave/stair}} at @s if entity @a[distance=..64,gamemode=adventure] run scoreboard players set near-stair ht_night 1
execute as {{body:wave/gate}} at @s if entity @a[distance=..64,gamemode=adventure] run scoreboard players set near-gate ht_night 1
execute as {{body:wave/tower}} at @s if entity @a[distance=..64,gamemode=adventure] run scoreboard players set near-tower ht_night 1
execute as {{body:wave/yard}} at @s if entity @a[distance=..64,gamemode=adventure] run scoreboard players set near-yard ht_night 1
execute as {{body:wave/home}} at @s if entity @a[distance=..64,gamemode=adventure] run scoreboard players set near-home ht_night 1
execute as {{body:wave/mud}} at @s if entity @a[distance=..64,gamemode=adventure] run scoreboard players set near-mud ht_night 1
bossbar add hometide:left ""
bossbar set hometide:left color red
bossbar set hometide:left max 40
scoreboard players set rush ht_night 1
scoreboard players set age ht_night 36
scoreboard players set next ht_night 0
scoreboard players set came ht_night 0
schedule function {{own:night/rush_count}} 10t
