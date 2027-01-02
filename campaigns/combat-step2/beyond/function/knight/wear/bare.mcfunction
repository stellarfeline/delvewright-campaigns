item replace entity @s armor.head with minecraft:air
item replace entity @s armor.chest with minecraft:air
item replace entity @s armor.legs with minecraft:air
item replace entity @s armor.feet with minecraft:air
execute at @s run playsound minecraft:item.armor.equip_leather player @a ~ ~ ~ 1 1
title @s actionbar "No armour"
scoreboard players set @s cs_tough 0
scoreboard players set @s cs_poise 0
scoreboard players set @s cs_set 0
