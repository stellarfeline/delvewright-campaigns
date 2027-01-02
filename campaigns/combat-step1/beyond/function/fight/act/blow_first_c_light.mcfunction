execute if score @s cs_t matches 2 run scoreboard players set @s cs_wind 0
execute if score @s cs_t matches 2 run execute at @s run playsound minecraft:entity.player.attack.sweep player @a ~ ~1 ~ 0.8 1.05
execute if score @s cs_t matches 2 run execute at @s run function combat-step1:fight/arc/blow_first_c_light
execute if score @s cs_t matches 2 run function combat-step1:fight/strike/blow_first_c_light
execute if score @s cs_t matches 3 run function combat-step1:fight/strike/blow_first_c_light
execute if score @s cs_t matches 1 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 4
execute if score @s cs_t matches 2 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 5
execute if score @s cs_t matches 3 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 6
execute if score @s cs_t matches 4 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 7
execute if score @s cs_t matches 6 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 8
execute if score @s cs_t matches 7 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 9
execute if score @s cs_t matches 8 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 10
execute if score @s cs_t matches 9 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 11
execute if score @s cs_t matches 10 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 12
execute if score @s cs_t matches 11 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 13
execute if score @s cs_t matches 12 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 1 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 110
execute if score @s cs_t matches 2 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 129
execute if score @s cs_t matches 3 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 130
execute if score @s cs_t matches 4 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 114
execute if score @s cs_t matches 5 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 131
execute if score @s cs_t matches 6 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 132
execute if score @s cs_t matches 7 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 133
execute if score @s cs_t matches 8 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 134
execute if score @s cs_t matches 9 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 135
execute if score @s cs_t matches 10 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 136
execute if score @s cs_t matches 11 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 137
execute if score @s cs_t matches 12 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 9 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 9 run scoreboard players set @s cs_open_r 1
execute if score @s cs_t matches 13.. run function combat-step1:fight/free
