execute if score @s cs_t matches 4 run scoreboard players set @s cs_wind 0
execute if score @s cs_t matches 4 run execute at @s run playsound minecraft:entity.player.attack.sweep player @a ~ ~1 ~ 0.8 1.2
execute if score @s cs_t matches 4 run execute at @s run function combat-step1:fight/arc/blow_second_a_light
execute if score @s cs_t matches 4 run function combat-step1:fight/strike/blow_second_a_light
execute if score @s cs_t matches 5 run function combat-step1:fight/strike/blow_second_a_light
execute if score @s cs_t matches 1 run scoreboard players set @s cs_frame 21
execute if score @s cs_t matches 2 run scoreboard players set @s cs_frame 22
execute if score @s cs_t matches 3 run scoreboard players set @s cs_frame 24
execute if score @s cs_t matches 4 run scoreboard players set @s cs_frame 26
execute if score @s cs_t matches 5 run scoreboard players set @s cs_frame 27
execute if score @s cs_t matches 6 run scoreboard players set @s cs_frame 28
execute if score @s cs_t matches 7 run scoreboard players set @s cs_frame 29
execute if score @s cs_t matches 8 run scoreboard players set @s cs_frame 30
execute if score @s cs_t matches 9 run scoreboard players set @s cs_frame 31
execute if score @s cs_t matches 10 run scoreboard players set @s cs_frame 33
execute if score @s cs_t matches 11 run scoreboard players set @s cs_frame 34
execute if score @s cs_t matches 12 run scoreboard players set @s cs_frame 35
execute if score @s cs_t matches 13 run scoreboard players set @s cs_frame 36
execute if score @s cs_t matches 11 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 10 run scoreboard players set @s cs_open_r 1
execute if score @s cs_t matches 14.. run function combat-step1:fight/free
