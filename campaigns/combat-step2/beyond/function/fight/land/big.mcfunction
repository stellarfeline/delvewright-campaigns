execute if score @a[tag=cs_me,limit=1] cs_landed matches 1 run return 0
scoreboard players set @a[tag=cs_me] cs_landed 1
scoreboard players set @a[tag=cs_me] cs_hold 4
scoreboard players add #struck kd 130
scoreboard players add #tip kd 38
scoreboard players add #landed cs 1
execute positioned ~0.65 ~0.65 ~0.65 run playsound minecraft:entity.player.attack.crit player @a ~ ~ ~ 1.4 0.6
execute positioned ~0.65 ~0.65 ~0.65 run playsound minecraft:block.anvil.land player @a ~ ~ ~ 0.5 1.3
execute positioned ~0.65 ~0.65 ~0.65 run playsound minecraft:item.mace.smash_ground player @a ~ ~ ~ 0.8 1.2
execute positioned ~0.65 ~0.65 ~0.65 run particle minecraft:enchanted_hit ~ ~ ~ 0.3 0.3 0.3 0.5 24 force
execute positioned ~0.65 ~0.65 ~0.65 run particle minecraft:wax_on ~ ~ ~ 0.25 0.25 0.25 6 14 force
