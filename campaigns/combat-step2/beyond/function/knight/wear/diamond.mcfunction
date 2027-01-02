item replace entity @s armor.head with minecraft:diamond_helmet
item replace entity @s armor.chest with minecraft:diamond_chestplate
item replace entity @s armor.legs with minecraft:diamond_leggings
item replace entity @s armor.feet with minecraft:diamond_boots
execute at @s run playsound minecraft:item.armor.equip_diamond player @a ~ ~ ~ 1 1
title @s actionbar "Diamond"
scoreboard players set @s cs_tough 27
scoreboard players set @s cs_poise 27
scoreboard players set @s cs_set 2
