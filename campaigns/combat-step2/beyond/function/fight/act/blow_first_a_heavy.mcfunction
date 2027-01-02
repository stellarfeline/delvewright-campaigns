execute if score @s cs_t matches 6 run scoreboard players set @s cs_wind 0
execute if score @s cs_t matches 6 run execute at @s run playsound minecraft:entity.player.attack.sweep player @a ~ ~1 ~ 0.8 1.05
execute if score @s cs_t matches 6 run execute at @s run function combat-step2:fight/arc/blow_first_a_heavy
execute if score @s cs_t matches 6 run function combat-step2:fight/strike/blow_first_a_heavy
execute if score @s cs_t matches 7 run function combat-step2:fight/strike/blow_first_a_heavy
execute if score @s cs_t matches 1 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 2
execute if score @s cs_t matches 2 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 3
execute if score @s cs_t matches 3 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 4
execute if score @s cs_t matches 6 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 5
execute if score @s cs_t matches 7 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 6
execute if score @s cs_t matches 8 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 7
execute if score @s cs_t matches 10 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 8
execute if score @s cs_t matches 11 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 9
execute if score @s cs_t matches 12 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 10
execute if score @s cs_t matches 13 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 11
execute if score @s cs_t matches 14 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 12
execute if score @s cs_t matches 15 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 13
execute if score @s cs_t matches 16 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 1 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 15
execute if score @s cs_t matches 2 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 16
execute if score @s cs_t matches 3 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 17
execute if score @s cs_t matches 4 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 18
execute if score @s cs_t matches 5 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 19
execute if score @s cs_t matches 6 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 20
execute if score @s cs_t matches 7 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 21
execute if score @s cs_t matches 8 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 22
execute if score @s cs_t matches 9 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 23
execute if score @s cs_t matches 10 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 24
execute if score @s cs_t matches 11 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 25
execute if score @s cs_t matches 12 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 26
execute if score @s cs_t matches 13 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 27
execute if score @s cs_t matches 14 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 28
execute if score @s cs_t matches 15 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 29
execute if score @s cs_t matches 16 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 12 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 14 run scoreboard players set @s cs_open_r 1
execute if score @s cs_t matches 14 run function combat-step2:fight/shield_up
execute if score @s cs_t matches 17.. run function combat-step2:fight/free
