execute if entity @e[type=!minecraft:player,tag=ht_end] run schedule function {{own:day/swept}} 5t
execute as @e[type=!minecraft:player,tag=ht_end,limit=64] run ride @s dismount
execute as @e[type=!minecraft:player,tag=ht_end,limit=64] at @s run tp @s ~ -128 ~
execute as @e[type=!minecraft:player,tag=ht_end,limit=64] run data modify entity @s Tags set value ["ht_body","ht_away"]
