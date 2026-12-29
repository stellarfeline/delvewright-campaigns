# Once a second, as the body: has it anybody to go for, and where has it got to?
scoreboard players set gait ht_night 0
scoreboard players add settled ht_night 1
execute store result score hp ht_night run data get entity @s Health
execute if score settled ht_night matches 8.. if score hp ht_night matches ..210 if score coats ht_night matches 3 run function {{own:night/guest/sheds}}
execute if score settled ht_night matches 8.. if score hp ht_night matches ..130 if score coats ht_night matches 2 run function {{own:night/guest/sheds}}
execute if score settled ht_night matches 8.. if score hp ht_night matches ..60 if score coats ht_night matches 1 run function {{own:night/guest/sheds}}
execute if entity @a[distance=..16,gamemode=adventure] run execute at @s run playsound minecraft:entity.warden.step hostile @a ~ ~ ~ 1.6 0.6
# `near`: how far off the nearest of the party is, squared. Nobody nearer than a second ago, and not in reach: it has lost them.
execute store result score gx ht_night run data get entity @s Pos[0]
execute store result score gy ht_night run data get entity @s Pos[1]
execute store result score gz ht_night run data get entity @s Pos[2]
scoreboard players operation at-x ht_night -= gx ht_night
scoreboard players operation at-z ht_night -= gz ht_night
scoreboard players add still ht_night 1
execute unless score at-x ht_night matches 0 run scoreboard players set still ht_night 0
execute unless score at-z ht_night matches 0 run scoreboard players set still ht_night 0
scoreboard players operation at-x ht_night = gx ht_night
scoreboard players operation at-z ht_night = gz ht_night
scoreboard players operation was ht_night = near ht_night
scoreboard players set near ht_night 999999
execute as @p[gamemode=adventure] store result score px ht_night run data get entity @s Pos[0]
execute as @p[gamemode=adventure] store result score pz ht_night run data get entity @s Pos[2]
scoreboard players operation px ht_night -= gx ht_night
scoreboard players operation pz ht_night -= gz ht_night
scoreboard players operation px ht_night *= px ht_night
scoreboard players operation pz ht_night *= pz ht_night
execute if entity @p[gamemode=adventure] run scoreboard players operation near ht_night = px ht_night
execute if entity @p[gamemode=adventure] run scoreboard players operation near ht_night += pz ht_night
# Everybody is far off: now and then it runs.
scoreboard players set rush ht_night 0
scoreboard players add rushes ht_night 1
execute if score rushes ht_night matches 7.. if score near ht_night matches 81..2500 unless score hold ht_night matches 1.. run function {{own:night/guest/rushes}}
scoreboard players add lost ht_night 1
execute if score near ht_night < was ht_night run scoreboard players set lost ht_night 0
execute if entity @a[distance=..8,gamemode=adventure] run scoreboard players set lost ht_night 0
execute if score hold ht_night matches 1.. run scoreboard players set lost ht_night 0
execute if score hold ht_night matches 1.. unless score held ht_night matches 5 run scoreboard players set still ht_night 0
# Eight seconds on one spot without a bite: it is after somebody it cannot get to.
execute if score still ht_night matches 8.. run scoreboard players set lost ht_night 60
# Past the harbour's mouth or down off the quay's outer side is the open sea, and it is not fought there.
execute if score gz ht_night matches 506.. run scoreboard players set lost ht_night 60
execute if score gz ht_night matches 464.. if score gx ht_night matches 156.. run scoreboard players set lost ht_night 60
execute if score gz ht_night matches 464.. if score gx ht_night matches ..96 run scoreboard players set lost ht_night 60
execute if score gy ht_night matches ..52 run scoreboard players set lost ht_night 60
execute if score gz ht_night matches 456.. if score beam ht_night matches 96..124 if score up-oil ht_night matches 1 unless score hold ht_night matches 1.. run function {{own:night/guest/lit}}
