execute if score @s cs_t matches 1 run attribute @s minecraft:movement_speed modifier remove combat-step1:act
execute if score @s cs_t matches 1 run attribute @s minecraft:movement_speed modifier add combat-step1:act 1.6 add_multiplied_total
execute if score @s cs_t matches 6 run attribute @s minecraft:movement_speed modifier remove combat-step1:act
execute if score @s cs_t matches 1 run scoreboard players set @s cs_safe 1
execute if score @s cs_t matches 7 run scoreboard players set @s cs_safe 0
execute if score @s cs_t matches 1 run attribute @s minecraft:scale modifier remove combat-step1:act
execute if score @s cs_t matches 1 run attribute @s minecraft:scale modifier add combat-step1:act -0.38 add_multiplied_total
execute if score @s cs_t matches 1 run execute at @s run particle minecraft:dust_plume ~ ~0.1 ~ 0.25 0.02 0.25 0.02 8
execute if score @s cs_t matches 8 run attribute @s minecraft:scale modifier remove combat-step1:act
execute if score @s cs_t matches 1 run scoreboard players set @s cs_frame 139
execute if score @s cs_t matches 10 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 10 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 13.. run function combat-step1:fight/free
