# As the carrier, where they are: it lies over their shoulders, and they are slow and harmless.
scoreboard players set here ht_sail 1
execute rotated ~ 0 positioned ^ ^1.22 ^-0.34 run tp @e[type=minecraft:block_display,tag=ht_sail_part,limit=8] ~ ~ ~ ~ 0
execute if score clock ht_sail matches 1 run effect give @s minecraft:weakness 2 9 true
execute if score clock ht_sail matches 1 run effect give @s minecraft:mining_fatigue 2 9 true
execute if score clock ht_sail matches 1 run effect give @s minecraft:slowness 2 0 true
# Where it will lie if they fall: where they last stood dry, half a second ago or more.
execute if score clock ht_sail matches 5 if predicate hometide:stands unless block ~ ~ ~ minecraft:water run tp @e[type=minecraft:marker,tag=ht_sail_good,limit=1] @e[type=minecraft:marker,tag=ht_sail_last,limit=1]
execute if score clock ht_sail matches 5 if predicate hometide:stands unless block ~ ~ ~ minecraft:water run tp @e[type=minecraft:marker,tag=ht_sail_last,limit=1] ~ ~ ~
execute unless score says ht_sail matches 1.. if entity @e[type=minecraft:zombie,distance=..4] run function {{own:night/sail/warned}}
execute unless score says ht_sail matches 1.. if entity @e[type=minecraft:husk,distance=..4] run function {{own:night/sail/warned}}
execute unless score says ht_sail matches 1.. if entity @e[type=minecraft:drowned,distance=..4] run function {{own:night/sail/warned}}
execute unless predicate hometide:bends run scoreboard players set bends ht_sail 0
execute if predicate hometide:bends run scoreboard players add bends ht_sail 1
execute if score bends ht_sail matches 9.. run function {{own:night/sail/laid}}
execute if score @s ht_sail_shot matches 1.. run function {{own:night/sail/slides}}
