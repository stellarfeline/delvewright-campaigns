# As one of them: what it has lost, to the nearest whole, is a blow by whoever struck it.
execute store result score has ht_night run data get entity @s Health 2
scoreboard players operation lost ht_night = @s ht_had
scoreboard players operation lost ht_night -= has ht_night
scoreboard players operation @s ht_had = has ht_night
execute unless score lost ht_night matches 1.. run return 0
execute if score has ht_night matches ..1024 run scoreboard players set hurt ht_night 1
execute store result score now ht_night run time query gametime
scoreboard players operation since ht_night = now ht_night
# In a wall the game takes 1 from it twice a second, and that is nobody's blow: the time anybody last struck it has not moved.
execute store result score stamp ht_night run data get entity @s HurtByTimestamp
scoreboard players add @s ht_by 0
execute if score stamp ht_night = @s ht_by run return run scoreboard players operation @s ht_wall = now ht_night
scoreboard players operation @s ht_by = stamp ht_night
scoreboard players set two ht_night 2
scoreboard players operation lost ht_night /= two ht_night
execute unless score lost ht_night matches 1.. run scoreboard players set lost ht_night 1
# Within half a second of another loss it only loses what this one has over that: the blow is both.
scoreboard players operation since ht_night -= @s ht_wall
execute if score since ht_night matches ..9 run scoreboard players add lost ht_night 1
scoreboard players operation since ht_night = now ht_night
scoreboard players operation since ht_night -= @s ht_struck
execute if score since ht_night matches ..9 run scoreboard players operation lost ht_night += @s ht_blow
execute if score lost ht_night matches 40.. run scoreboard players set lost ht_night 40
scoreboard players operation @s ht_struck = now ht_night
scoreboard players operation @s ht_blow = lost ht_night
execute on attacker if entity @s[type=minecraft:player] run scoreboard players operation @s ht_blow > lost ht_night
