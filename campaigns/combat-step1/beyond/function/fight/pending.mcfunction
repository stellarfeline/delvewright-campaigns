execute if score @s cs_safe matches 1 run return run function combat-step1:fight/dodged
scoreboard players remove @s cs_pend 1
execute if score @s cs_pend matches 0 if score @s cs_pend_k matches 0 run return run function combat-step1:fight/wound/sweep
execute if score @s cs_pend matches 0 if score @s cs_pend_k matches 1 run return run function combat-step1:fight/wound/overhead
