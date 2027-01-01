scoreboard players set @s cs_rl_t 99
execute if score @s cs_fast matches 4.. run scoreboard players set @s cs_turned 3
scoreboard players operation #since cs = @s cs_rr_t
execute if score @s cs_any_t < #since cs run scoreboard players operation #since cs = @s cs_any_t
scoreboard players set @s cs_any_t 99
execute if score #since cs matches ..8 run return run function combat-step1:fight/tapped_rr
scoreboard players set @s cs_rr_t 0
