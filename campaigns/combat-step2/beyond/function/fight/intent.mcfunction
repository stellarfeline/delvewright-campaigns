execute if score @s cs_want matches 1 if score @s cs_open_b matches 1 run return run function combat-step2:fight/begin_blow
execute if score @s cs_want matches 2 if score @s cs_open_r matches 1 run return run function combat-step2:fight/begin_roll
execute if score @s cs_want matches 3 if score @s cs_open_b matches 1 run return run function combat-step2:fight/begin_big
