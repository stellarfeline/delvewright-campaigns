# A coat comes off: burnt, or beaten through.
execute if score coats ht_night matches ..0 run return 0
execute if score coats ht_night matches 1 run kill @e[type=minecraft:block_display,tag=ht_guest_coat-1]
execute if score coats ht_night matches 2 run kill @e[type=minecraft:block_display,tag=ht_guest_coat-2]
execute if score coats ht_night matches 3 run kill @e[type=minecraft:block_display,tag=ht_guest_coat-3]
scoreboard players remove coats ht_night 1
particle minecraft:splash ~ ~4 ~ 2.6 2.4 2.6 0.2 300 force
particle minecraft:cloud ~ ~4 ~ 2.2 2 2.2 0.08 60 force
execute at @s run playsound minecraft:entity.generic.extinguish_fire hostile @a ~ ~ ~ 2 0.6
execute at @s run playsound minecraft:entity.elder_guardian.hurt hostile @a ~ ~ ~ 2 0.6
execute if score coats ht_night matches 2 run title @a[distance=..48] actionbar "The harbour runs off it. There is weed underneath."
execute if score coats ht_night matches 1 run title @a[distance=..48] actionbar "The weed is gone. There is stone underneath."
execute if score coats ht_night matches 0 run title @a[distance=..48] actionbar "Nothing is left between you and it."
