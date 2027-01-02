execute if score @a[tag=cs_me,limit=1] cs_landed matches 1 run return 0
scoreboard players set @a[tag=cs_me] cs_landed 1
scoreboard players set @a[tag=cs_me] cs_hold 2
scoreboard players add #struck kd 60
scoreboard players add #tip kd 10
scoreboard players add #landed cs 1
execute positioned ~0.65 ~0.65 ~0.65 run playsound minecraft:entity.player.attack.strong player @a ~ ~ ~ 1.2 0.9
execute positioned ~0.65 ~0.65 ~0.65 run particle minecraft:crit ~ ~ ~ 0.2 0.2 0.2 0.5 12 force
