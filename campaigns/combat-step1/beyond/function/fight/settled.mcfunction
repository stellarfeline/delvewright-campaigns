attribute @s minecraft:jump_strength base set 0.42
attribute @s minecraft:step_height base set 0.6
attribute @s minecraft:sneaking_speed base set 0.3
execute if score @s cs_key matches 0 run attribute @s minecraft:jump_strength base set 0
execute if score @s cs_key matches 0 run attribute @s minecraft:step_height base set 1.05
execute if score @s cs_key matches 1 run attribute @s minecraft:sneaking_speed base set 1
execute if score @s cs_key matches 3 run attribute @s minecraft:sneaking_speed base set 1
attribute @s minecraft:movement_speed modifier remove combat-step1:run
scoreboard players set @s cs_say 0
scoreboard players set @s cs_mode_shown -1
scoreboard players set @s cs_lift 0
