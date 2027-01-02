execute if score @s cs_stam matches ..0 run return run function combat-step2:fight/spent_roll
scoreboard players operation @s cs_went = @s cs_dir
execute if score @s cs_went matches 0 run scoreboard players operation @s cs_went = @s cs_want_d
scoreboard players add @s cs_rolls 1
execute if score @s cs_went matches 0 run return run function combat-step2:fight/begin_step_back
execute if score @s cs_weight matches 0 run return run function combat-step2:fight/start/roll_thrown_heavy
