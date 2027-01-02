execute if score @s cs_t matches 1 run function combat-step2:fight/go/step_back_thrown_heavy
execute if score @s cs_t matches 1 run scoreboard players set @s cs_safe 1
execute if score @s cs_t matches 4 run scoreboard players set @s cs_safe 0
execute if score @s cs_t matches 1 run execute at @s run particle minecraft:dust_plume ~ ~0.1 ~ 0.25 0.02 0.25 0.02 8
execute if score @s cs_t matches 3 run execute at @s run particle minecraft:dust_plume ~ ~0.1 ~ 0.25 0.02 0.25 0.02 8
execute if score @s cs_t matches 5 run execute at @s run particle minecraft:dust_plume ~ ~0.1 ~ 0.25 0.02 0.25 0.02 8
execute if score @s cs_t matches 1 run scoreboard players set @s cs_frame 104
execute if score @s cs_t matches 8 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 8 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 11.. run function combat-step2:fight/free
