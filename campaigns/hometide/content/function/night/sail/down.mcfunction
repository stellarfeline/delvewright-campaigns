# Here.
scoreboard players add gen ht_sail 1
scoreboard players set state ht_sail 2
scoreboard players set bends ht_sail 0
execute rotated ~ 0 run tp @e[type=minecraft:block_display,tag=ht_sail_part,limit=8] ~ ~0.2 ~ ~ 0
tp @e[type=minecraft:interaction,tag=ht_sail_box,limit=1] ~ ~ ~
data modify entity @e[type=minecraft:interaction,tag=ht_sail_box,limit=1] width set value 1.5f
data modify entity @e[type=minecraft:interaction,tag=ht_sail_box,limit=1] height set value 0.6f
execute as @e[type=minecraft:block_display,tag=ht_sail_part,limit=8] run data modify entity @s Glowing set value 1b
execute at @e[type=minecraft:interaction,tag=ht_sail_box,limit=1] run playsound minecraft:block.wool.place neutral @a ~ ~ ~ 1.4 0.6
