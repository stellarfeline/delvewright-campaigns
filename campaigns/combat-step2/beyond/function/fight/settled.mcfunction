scoreboard players set @s cs_mode_shown -1
scoreboard players set @s cs_lift 0
attribute @s minecraft:movement_speed modifier remove combat-step2:run
attribute @s minecraft:jump_strength base set 0.42
execute if score @s cs_mode matches 0 run attribute @s minecraft:sneaking_speed base set 1
execute if score @s cs_mode matches 1 run attribute @s minecraft:sneaking_speed base set 0.3
function combat-step2:fight/free
function combat-step2:fight/outfit
