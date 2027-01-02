scoreboard players set #since cs 9
scoreboard players set #tapped cs 0
execute if score @s cs_rf_t < #since cs run scoreboard players set #tapped cs 1
execute if score @s cs_rf_t < #since cs run scoreboard players operation #since cs = @s cs_rf_t
execute if score @s cs_rb_t < #since cs run scoreboard players set #tapped cs 2
execute if score @s cs_rb_t < #since cs run scoreboard players operation #since cs = @s cs_rb_t
execute if score @s cs_rl_t < #since cs run scoreboard players set #tapped cs 4
execute if score @s cs_rl_t < #since cs run scoreboard players operation #since cs = @s cs_rl_t
execute if score @s cs_rr_t < #since cs run scoreboard players set #tapped cs 8
execute if score @s cs_rr_t < #since cs run scoreboard players operation #since cs = @s cs_rr_t
execute if score #tapped cs matches 1.. run return run function combat-step1:fight/wish
execute if score #faster cs matches 5.. run scoreboard players set @s cs_any_t 0
