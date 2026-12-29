# Every tick, from the castle to the boat.
execute unless score state ht_sail matches 1.. run return 0
scoreboard players add gen ht_sail 0
scoreboard players set here ht_sail 0
scoreboard players add clock ht_sail 1
execute if score says ht_sail matches 1.. run scoreboard players remove says ht_sail 1
execute as @e[type=minecraft:player,gamemode=adventure,limit=20] run scoreboard players add @s ht_sail 0
execute if score state ht_sail matches 1 as @e[type=minecraft:player,gamemode=adventure,limit=20] if score @s ht_sail = gen ht_sail at @s run function {{own:night/sail/carried}}
execute if score state ht_sail matches 1 if score here ht_sail matches 0 at @e[type=minecraft:marker,tag=ht_sail_good,limit=1] run function {{own:night/sail/down}}
execute if score state ht_sail matches 2 as @e[type=minecraft:interaction,tag=ht_sail_box,limit=1] on target run function {{own:night/sail/taken}}
data remove entity @e[type=minecraft:interaction,tag=ht_sail_box,limit=1] interaction
execute if score clock ht_sail matches 10.. run scoreboard players set clock ht_sail 0
scoreboard players set boat ht_sail 0
execute positioned {{pos:anchor/lock}} if entity @e[type=minecraft:block_display,tag=ht_sail_part,limit=8,distance=..7] run scoreboard players set boat ht_sail 1
schedule function {{own:night/sail/keeps}} 1t
