execute if score @s cs_t matches 4 run scoreboard players set @s cs_wind 0
execute if score @s cs_t matches 4 run execute at @s run playsound minecraft:entity.player.attack.sweep player @a ~ ~1 ~ 0.8 1.05
execute if score @s cs_t matches 4 run execute at @s run function combat-step1:fight/arc/blow_first_a_light
execute if score @s cs_t matches 4 run function combat-step1:fight/strike/blow_first_a_light
execute if score @s cs_t matches 5 run function combat-step1:fight/strike/blow_first_a_light
execute if score @s cs_t matches 1 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 3
execute if score @s cs_t matches 2 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 4
execute if score @s cs_t matches 4 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 5
execute if score @s cs_t matches 5 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 6
execute if score @s cs_t matches 6 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 7
execute if score @s cs_t matches 8 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 8
execute if score @s cs_t matches 9 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 9
execute if score @s cs_t matches 10 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 45
execute if score @s cs_t matches 11 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 46
execute if score @s cs_t matches 12 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 1 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 16
execute if score @s cs_t matches 2 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 48
execute if score @s cs_t matches 3 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 49
execute if score @s cs_t matches 4 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 20
execute if score @s cs_t matches 5 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 50
execute if score @s cs_t matches 6 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 51
execute if score @s cs_t matches 7 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 52
execute if score @s cs_t matches 8 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 53
execute if score @s cs_t matches 9 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 54
execute if score @s cs_t matches 10 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 55
execute if score @s cs_t matches 11 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 56
execute if score @s cs_t matches 12 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 9 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 9 run scoreboard players set @s cs_open_r 1
execute if score @s cs_t matches 13.. run function combat-step1:fight/free
