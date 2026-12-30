# Every two ticks: the blow of each of the party's, the heaviest of what it struck at once.
scoreboard players set @a ht_blow 0
scoreboard players set hurt ht_night 0
execute as @e[type=minecraft:bat,tag=ht_hull,limit=56] run function {{own:night/guest/feels}}
# Half of what they have is gone: they are made whole, which moves that time as well.
execute if score hurt ht_night matches 1 as @e[type=minecraft:bat,tag=ht_hull,limit=56] run data modify entity @s Health set value 1024f
execute if score hurt ht_night matches 1 as @e[type=minecraft:bat,tag=ht_hull,limit=56] store result score @s ht_by run data get entity @s HurtByTimestamp
execute if score hurt ht_night matches 1 run scoreboard players set @e[type=minecraft:bat,tag=ht_hull,limit=56] ht_had 2048
