item replace entity @s armor.head with minecraft:iron_helmet
item replace entity @s armor.chest with minecraft:iron_chestplate
item replace entity @s armor.legs with minecraft:iron_leggings
item replace entity @s armor.feet with minecraft:iron_boots
execute at @s run playsound minecraft:item.armor.equip_iron player @a ~ ~ ~ 1 1
title @s actionbar "Iron"
scoreboard players set @s cs_tough 15
scoreboard players set @s cs_poise 15
scoreboard players set @s cs_set 1
