# As whoever pressed it: 1 has none yet, 0 has one, 2 has one and few arrows.
scoreboard objectives add ht_rack dummy
scoreboard players set @s ht_rack 1
scoreboard objectives add ht_arrows dummy
execute if items entity @s container.* minecraft:iron_spear run scoreboard players set @s ht_rack 0
execute if items entity @s weapon.offhand minecraft:iron_spear run scoreboard players set @s ht_rack 0
execute if items entity @s player.cursor minecraft:iron_spear run scoreboard players set @s ht_rack 0
