execute if score @s cs_hold matches 1.. run return run scoreboard players remove @s cs_hold 1
scoreboard players add @s cs_t 1
execute if score @s cs_act matches 1 run return run function combat-step2:fight/act/blow_first_a_heavy
execute if score @s cs_act matches 2 run return run function combat-step2:fight/act/blow_second_a_heavy
execute if score @s cs_act matches 3 run return run function combat-step2:fight/act/big
execute if score @s cs_act matches 4 run return run function combat-step2:fight/act/roll_thrown_heavy
execute if score @s cs_act matches 5 run return run function combat-step2:fight/act/step_back_thrown_heavy
execute if score @s cs_act matches 6 run return run function combat-step2:fight/act/reel
