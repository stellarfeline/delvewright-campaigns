# `ht_lost`: for how long yet a death of this player's in this fight still counts, in steps of the fight.
scoreboard players remove @a[scores={ht_lost=1..}] ht_lost 1
scoreboard players add @a ht_lost 0
scoreboard players set @a[scores={ht_died=1..}] ht_lost 600
scoreboard players set @a ht_died 0
# Whoever still lies there has lost, and the party is not asked before everybody is up: that moment is the wipe's own, if they all lay there at once.
scoreboard players add all-back ht_night 1
execute as @a[gamemode=!spectator] if data entity @s {Health:0.0f} run scoreboard players set all-back ht_night 0
execute as @a[gamemode=!spectator] if data entity @s {Health:0.0f} run scoreboard players set @s ht_lost 600
scoreboard players set beaten ht_night 0
execute if score all-back ht_night matches 3.. if entity {{body:wave/guest}} if entity @a[gamemode=!spectator] run scoreboard players set beaten ht_night 1
execute as @a[gamemode=!spectator] unless score @s ht_lost matches 1.. run scoreboard players set beaten ht_night 0
