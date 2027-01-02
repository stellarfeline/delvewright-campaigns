execute if score @s cs_stam matches ..0 run return run function combat-step1:fight/spent_blow
execute if score @s cs_chain matches 1 run return run function combat-step1:fight/begin_second
execute if score @s cs_blow matches 0 if score @s cs_weight matches 0 run return run function combat-step1:fight/start/blow_first_a_heavy
execute if score @s cs_blow matches 0 if score @s cs_weight matches 1 run return run function combat-step1:fight/start/blow_first_a_light
execute if score @s cs_blow matches 1 if score @s cs_weight matches 0 run return run function combat-step1:fight/start/blow_first_b_heavy
execute if score @s cs_blow matches 1 if score @s cs_weight matches 1 run return run function combat-step1:fight/start/blow_first_b_light
execute if score @s cs_blow matches 2 if score @s cs_weight matches 0 run return run function combat-step1:fight/start/blow_first_c_heavy
execute if score @s cs_blow matches 2 if score @s cs_weight matches 1 run return run function combat-step1:fight/start/blow_first_c_light
