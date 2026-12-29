# As whoever pressed it: 1 has none yet, 0 has one, 2 has one and few arrows.
scoreboard objectives add ht_rack dummy
scoreboard players set @s ht_rack 1
scoreboard objectives add ht_arrows dummy
execute if items entity @s container.* minecraft:crossbow run scoreboard players set @s ht_rack 0
execute if items entity @s weapon.offhand minecraft:crossbow run scoreboard players set @s ht_rack 0
execute if items entity @s player.cursor minecraft:crossbow run scoreboard players set @s ht_rack 0
execute store result score @s ht_arrows if items entity @s container.* minecraft:arrow
execute if score @s ht_rack matches 0 if score @s ht_arrows matches ..31 run scoreboard players set @s ht_rack 2
