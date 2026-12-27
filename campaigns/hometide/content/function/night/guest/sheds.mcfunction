# A coat comes off: burnt, or beaten through.
execute unless score coats ht_night matches 1.. run return 0
execute if score coats ht_night matches 1 run kill @e[type=minecraft:block_display,tag=ht_guest_coat-1]
execute if score coats ht_night matches 2 run kill @e[type=minecraft:block_display,tag=ht_guest_coat-2]
execute if score coats ht_night matches 3 run kill @e[type=minecraft:block_display,tag=ht_guest_coat-3]
scoreboard players remove coats ht_night 1
particle minecraft:splash ~ ~4 ~ 2.6 2.4 2.6 0.2 300 force
particle minecraft:cloud ~ ~4 ~ 2.2 2 2.2 0.08 60 force
execute at @s run playsound minecraft:entity.generic.extinguish_fire hostile @a ~ ~ ~ 2 0.6
execute at @s run playsound minecraft:entity.elder_guardian.hurt hostile @a ~ ~ ~ 2 0.6
execute if score coats ht_night matches 2 run function {{own:tell/coat_2}}
execute if score coats ht_night matches 1 run function {{own:tell/coat_1}}
execute if score coats ht_night matches 0 run function {{own:tell/coat_0}}
