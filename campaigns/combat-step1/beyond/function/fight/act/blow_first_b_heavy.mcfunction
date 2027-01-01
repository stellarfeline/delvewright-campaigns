execute if score @s cs_t matches 1 run scoreboard players set @s cs_frame 9
execute if score @s cs_t matches 2 run scoreboard players set @s cs_frame 10
execute if score @s cs_t matches 3 run scoreboard players set @s cs_frame 11
execute if score @s cs_t matches 4 run scoreboard players set @s cs_frame 12
execute if score @s cs_t matches 6 run scoreboard players set @s cs_frame 13
execute if score @s cs_t matches 8 run scoreboard players set @s cs_frame 14
execute if score @s cs_t matches 9 run scoreboard players set @s cs_frame 15
execute if score @s cs_t matches 11 run scoreboard players set @s cs_frame 16
execute if score @s cs_t matches 13 run scoreboard players set @s cs_frame 17
execute if score @s cs_t matches 15 run scoreboard players set @s cs_frame 18
execute if score @s cs_t matches 11 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 13 run scoreboard players set @s cs_open_r 1
execute if score @s cs_t matches 16.. run function combat-step1:fight/free
