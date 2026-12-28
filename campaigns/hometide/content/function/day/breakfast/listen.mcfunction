# Whoever touches her, the party has: once in a while, not once a tick.
execute unless score kelda-listens ht_day matches 1 run return 0
scoreboard players remove kelda-rest ht_day 1
scoreboard players remove kelda-purr ht_day 1
scoreboard players remove kelda-left ht_day 1
execute if score kelda-purr ht_day matches ..0 run execute at @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] run playsound minecraft:entity.cat.purr neutral @a ~ ~ ~ 0.8 0.9
execute if score kelda-purr ht_day matches ..0 run scoreboard players set kelda-purr ht_day 46
execute if score kelda-left ht_day matches ..0 run function {{own:day/breakfast/clicked}}
execute as @e[type=minecraft:interaction,tag=ht_day_kelda-box,limit=8] if data entity @s interaction run function {{own:day/breakfast/clicked}}
execute as @e[type=minecraft:interaction,tag=ht_day_kelda-box,limit=8] if data entity @s attack run function {{own:day/breakfast/clicked}}
execute as @e[type=minecraft:interaction,tag=ht_day_kelda-box,limit=8] run data remove entity @s interaction
execute as @e[type=minecraft:interaction,tag=ht_day_kelda-box,limit=8] run data remove entity @s attack
schedule function {{own:day/breakfast/listen}} 1t
