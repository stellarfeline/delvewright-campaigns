execute if score @s cs_t matches 1 run function combat-step1:fight/go/step_back_thrown_light
execute if score @s cs_t matches 1 run scoreboard players set @s cs_safe 1
execute if score @s cs_t matches 5 run scoreboard players set @s cs_safe 0
execute if score @s cs_t matches 1 run scoreboard players set @s cs_frame 139
execute if score @s cs_t matches 6 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 6 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 9.. run function combat-step1:fight/free
