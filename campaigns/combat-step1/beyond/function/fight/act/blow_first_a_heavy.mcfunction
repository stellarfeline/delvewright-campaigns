execute if score @s cs_t matches 6 run scoreboard players set @s cs_wind 0
execute if score @s cs_t matches 6 run execute at @s run playsound minecraft:entity.player.attack.sweep player @a ~ ~1 ~ 0.8 1.05
execute if score @s cs_t matches 6 run execute at @s run function combat-step1:fight/arc/blow_first_a_heavy
execute if score @s cs_t matches 6 run function combat-step1:fight/strike/blow_first_a_heavy
execute if score @s cs_t matches 7 run function combat-step1:fight/strike/blow_first_a_heavy
execute if score @s cs_t matches 1 run scoreboard players set @s cs_frame 2
execute if score @s cs_t matches 2 run scoreboard players set @s cs_frame 3
execute if score @s cs_t matches 3 run scoreboard players set @s cs_frame 4
execute if score @s cs_t matches 4 run scoreboard players set @s cs_frame 5
execute if score @s cs_t matches 5 run scoreboard players set @s cs_frame 6
execute if score @s cs_t matches 6 run scoreboard players set @s cs_frame 8
execute if score @s cs_t matches 7 run scoreboard players set @s cs_frame 9
execute if score @s cs_t matches 8 run scoreboard players set @s cs_frame 10
execute if score @s cs_t matches 9 run scoreboard players set @s cs_frame 11
execute if score @s cs_t matches 10 run scoreboard players set @s cs_frame 12
execute if score @s cs_t matches 11 run scoreboard players set @s cs_frame 13
execute if score @s cs_t matches 12 run scoreboard players set @s cs_frame 14
execute if score @s cs_t matches 13 run scoreboard players set @s cs_frame 15
execute if score @s cs_t matches 14 run scoreboard players set @s cs_frame 16
execute if score @s cs_t matches 15 run scoreboard players set @s cs_frame 17
execute if score @s cs_t matches 16 run scoreboard players set @s cs_frame 18
execute if score @s cs_t matches 12 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 14 run scoreboard players set @s cs_open_r 1
execute if score @s cs_t matches 17.. run function combat-step1:fight/free
