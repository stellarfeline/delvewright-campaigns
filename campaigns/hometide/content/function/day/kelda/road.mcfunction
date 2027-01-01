# Every tick while she is on the road. Is anybody making for the pond without her?
scoreboard players set kelda-ahead ht_day 0
execute positioned {{pos:anchor/cat-spot}} as @a[gamemode=adventure,distance=..64] at @s unless entity @e[type=minecraft:cat,tag=ht_day_leader,limit=1,distance=..24] run scoreboard players set kelda-ahead ht_day 1
# Then she is there, as soon as nobody sees her go; until then she runs.
execute if score kelda-ahead ht_day matches 1 at @e[type=minecraft:cat,tag=ht_day_leader,limit=1] unless entity @a[distance=..48] run return run function {{own:day/kelda/unseen}}
function {{own:day/kelda/step}}
execute if score kelda-ahead ht_day matches 1 run function {{own:day/kelda/step}}
execute if score kelda-ahead ht_day matches 1 run function {{own:day/kelda/step}}
execute if score kelda-road ht_day matches ..3550 run schedule function {{own:day/kelda/road}} 1t
