execute if score @s cs_t matches 3 run scoreboard players set @s cs_wind 0
execute if score @s cs_t matches 3 run execute at @s run playsound minecraft:entity.player.attack.sweep player @a ~ ~1 ~ 0.8 1.05
execute if score @s cs_t matches 3 run execute at @s run function combat-step1:fight/arc/blow_first_c_heavy
execute if score @s cs_t matches 3 run function combat-step1:fight/strike/blow_first_c_heavy
execute if score @s cs_t matches 4 run function combat-step1:fight/strike/blow_first_c_heavy
execute if score @s cs_t matches 1 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 4
execute if score @s cs_t matches 3 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 5
execute if score @s cs_t matches 4 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 6
execute if score @s cs_t matches 5 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 7
execute if score @s cs_t matches 7 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 8
execute if score @s cs_t matches 8 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 9
execute if score @s cs_t matches 9 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 102
execute if score @s cs_t matches 10 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 103
execute if score @s cs_t matches 11 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 104
execute if score @s cs_t matches 12 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 63
execute if score @s cs_t matches 13 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 105
execute if score @s cs_t matches 14 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 106
execute if score @s cs_t matches 15 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 107
execute if score @s cs_t matches 16 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 1 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 109
execute if score @s cs_t matches 2 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 110
execute if score @s cs_t matches 3 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 111
execute if score @s cs_t matches 4 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 112
execute if score @s cs_t matches 5 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 113
execute if score @s cs_t matches 6 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 114
execute if score @s cs_t matches 7 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 95
execute if score @s cs_t matches 8 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 115
execute if score @s cs_t matches 9 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 116
execute if score @s cs_t matches 10 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 117
execute if score @s cs_t matches 11 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 118
execute if score @s cs_t matches 12 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 119
execute if score @s cs_t matches 13 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 120
execute if score @s cs_t matches 14 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 121
execute if score @s cs_t matches 15 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 122
execute if score @s cs_t matches 16 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 12 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 14 run scoreboard players set @s cs_open_r 1
execute if score @s cs_t matches 17.. run function combat-step1:fight/free
