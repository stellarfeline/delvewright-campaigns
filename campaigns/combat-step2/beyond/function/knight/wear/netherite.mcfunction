item replace entity @s armor.head with minecraft:netherite_helmet
item replace entity @s armor.chest with minecraft:netherite_chestplate
item replace entity @s armor.legs with minecraft:netherite_leggings
item replace entity @s armor.feet with minecraft:netherite_boots
execute at @s run playsound minecraft:item.armor.equip_netherite player @a ~ ~ ~ 1 1
title @s actionbar "Netherite"
scoreboard players set @s cs_tough 39
scoreboard players set @s cs_poise 39
scoreboard players set @s cs_set 3
