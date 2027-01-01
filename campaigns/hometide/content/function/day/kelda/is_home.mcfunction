# She of the bench takes the place of her who walked, in the same tick.
execute if entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1] run schedule function {{own:day/swept}} 5t
execute as @e[type=minecraft:cat,tag=ht_day_leader,limit=1] run ride @s dismount
execute as @e[type=minecraft:cat,tag=ht_day_leader,limit=1] at @s run tp @s ~ -128 ~
execute as @e[type=minecraft:cat,tag=ht_day_leader,limit=1] run data modify entity @s Tags set value ["ht_body","ht_away"]
# If the server stopped at this very moment, her who walked is not back yet: once more, then.
schedule function {{own:day/kelda/is_gone}} 200t
