execute if score @s cs_hold matches 1.. run return run scoreboard players remove @s cs_hold 1
scoreboard players add @s cs_t 1
execute if score @s cs_act matches 1 run return run function combat-step1:fight/act/blow_first_a_heavy
execute if score @s cs_act matches 2 run return run function combat-step1:fight/act/blow_second_a_heavy
execute if score @s cs_act matches 3 run return run function combat-step1:fight/act/blow_first_a_light
execute if score @s cs_act matches 4 run return run function combat-step1:fight/act/blow_second_a_light
execute if score @s cs_act matches 5 run return run function combat-step1:fight/act/blow_first_b_heavy
execute if score @s cs_act matches 6 run return run function combat-step1:fight/act/blow_second_b_heavy
execute if score @s cs_act matches 7 run return run function combat-step1:fight/act/blow_first_b_light
execute if score @s cs_act matches 8 run return run function combat-step1:fight/act/blow_second_b_light
execute if score @s cs_act matches 9 run return run function combat-step1:fight/act/blow_first_c_heavy
execute if score @s cs_act matches 10 run return run function combat-step1:fight/act/blow_second_c_heavy
execute if score @s cs_act matches 11 run return run function combat-step1:fight/act/blow_first_c_light
execute if score @s cs_act matches 12 run return run function combat-step1:fight/act/blow_second_c_light
execute if score @s cs_act matches 13 run return run function combat-step1:fight/act/roll_thrown_heavy
execute if score @s cs_act matches 14 run return run function combat-step1:fight/act/roll_burst_heavy
execute if score @s cs_act matches 15 run return run function combat-step1:fight/act/roll_leap_heavy
execute if score @s cs_act matches 16 run return run function combat-step1:fight/act/step_back_thrown_heavy
execute if score @s cs_act matches 17 run return run function combat-step1:fight/act/step_back_leap_heavy
execute if score @s cs_act matches 18 run return run function combat-step1:fight/act/roll_thrown_light
execute if score @s cs_act matches 19 run return run function combat-step1:fight/act/roll_burst_light
execute if score @s cs_act matches 20 run return run function combat-step1:fight/act/roll_leap_light
execute if score @s cs_act matches 21 run return run function combat-step1:fight/act/step_back_thrown_light
execute if score @s cs_act matches 22 run return run function combat-step1:fight/act/step_back_leap_light
execute if score @s cs_act matches 23 run return run function combat-step1:fight/act/stagger_sweep
execute if score @s cs_act matches 24 run return run function combat-step1:fight/act/stagger_overhead
