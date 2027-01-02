execute if score @s cs_blow matches 0 if score @s cs_weight matches 0 run return run function combat-step1:fight/start/blow_second_a_heavy
execute if score @s cs_blow matches 0 if score @s cs_weight matches 1 run return run function combat-step1:fight/start/blow_second_a_light
execute if score @s cs_blow matches 1 if score @s cs_weight matches 0 run return run function combat-step1:fight/start/blow_second_b_heavy
execute if score @s cs_blow matches 1 if score @s cs_weight matches 1 run return run function combat-step1:fight/start/blow_second_b_light
execute if score @s cs_blow matches 2 if score @s cs_weight matches 0 run return run function combat-step1:fight/start/blow_second_c_heavy
execute if score @s cs_blow matches 2 if score @s cs_weight matches 1 run return run function combat-step1:fight/start/blow_second_c_light
