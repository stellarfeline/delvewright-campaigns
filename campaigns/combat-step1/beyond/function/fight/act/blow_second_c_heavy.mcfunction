execute if score @s cs_t matches 3 run scoreboard players set @s cs_wind 0
execute if score @s cs_t matches 3 run execute at @s run playsound minecraft:entity.player.attack.sweep player @a ~ ~1 ~ 0.8 1.2
execute if score @s cs_t matches 3 run execute at @s run function combat-step1:fight/arc/blow_second_c_heavy
execute if score @s cs_t matches 3 run function combat-step1:fight/strike/blow_second_c_heavy
execute if score @s cs_t matches 4 run function combat-step1:fight/strike/blow_second_c_heavy
execute if score @s cs_t matches 1 run scoreboard players set @s cs_frame 33
execute if score @s cs_t matches 3 run scoreboard players set @s cs_frame 34
execute if score @s cs_t matches 4 run scoreboard players set @s cs_frame 35
execute if score @s cs_t matches 5 run scoreboard players set @s cs_frame 36
execute if score @s cs_t matches 7 run scoreboard players set @s cs_frame 37
execute if score @s cs_t matches 8 run scoreboard players set @s cs_frame 38
execute if score @s cs_t matches 9 run scoreboard players set @s cs_frame 124
execute if score @s cs_t matches 10 run scoreboard players set @s cs_frame 59
execute if score @s cs_t matches 11 run scoreboard players set @s cs_frame 125
execute if score @s cs_t matches 12 run scoreboard players set @s cs_frame 41
execute if score @s cs_t matches 13 run scoreboard players set @s cs_frame 126
execute if score @s cs_t matches 14 run scoreboard players set @s cs_frame 60
execute if score @s cs_t matches 15 run scoreboard players set @s cs_frame 127
execute if score @s cs_t matches 16 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 13 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 13 run scoreboard players set @s cs_open_r 1
execute if score @s cs_t matches 17.. run function combat-step1:fight/free
