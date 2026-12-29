# While the party stands on next year's quay: she turns to whoever is nearest, and asks again if nobody answers.
execute unless score {{score:state/year-later}} matches 1 run return 0
execute as @e[type=minecraft:mannequin,tag=ht_end_hello,limit=1] at @s if entity @a[gamemode=adventure,distance=..24] run rotate @s facing entity @p[gamemode=adventure] eyes
scoreboard players add greets ht_day 1
execute if score greets ht_day matches 60.. run scoreboard players set greets ht_day 0
execute if score greets ht_day matches 10 run execute positioned {{pos:anchor/later-guest}} run function {{own:tell/is_this_kelderby}}
execute if score greets ht_day matches 10 run execute positioned {{pos:anchor/later-guest}} run playsound minecraft:entity.villager.ambient neutral @a ~ ~ ~ 1 1.3
schedule function {{own:day/end/greets}} 2t
