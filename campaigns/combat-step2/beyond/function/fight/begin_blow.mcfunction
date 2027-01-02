execute if score @s cs_stam matches ..0 run return run function combat-step2:fight/spent_blow
execute if score @s cs_chain matches 1 run return run function combat-step2:fight/begin_second
execute if score @s cs_blow matches 0 if score @s cs_weight matches 0 run return run function combat-step2:fight/start/blow_first_a_heavy
