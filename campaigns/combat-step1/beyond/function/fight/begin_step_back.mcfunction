execute if score @s cs_lift matches 1 if score @s cs_weight matches 0 run return run function combat-step1:fight/start/step_back_leap_heavy
execute if score @s cs_lift matches 1 if score @s cs_weight matches 1 run return run function combat-step1:fight/start/step_back_leap_light
execute if score @s cs_weight matches 0 run return run function combat-step1:fight/start/step_back_thrown_heavy
execute if score @s cs_weight matches 1 run return run function combat-step1:fight/start/step_back_thrown_light
