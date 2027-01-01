scoreboard players set @s cs_rf_t 99
scoreboard players operation #since cs = @s cs_rb_t
execute if score @s cs_any_t < #since cs run scoreboard players operation #since cs = @s cs_any_t
scoreboard players set @s cs_any_t 99
execute if score #since cs matches ..8 run return run function combat-step1:fight/tapped_rb
scoreboard players set @s cs_rb_t 0
