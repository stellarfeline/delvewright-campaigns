scoreboard players set #along cs 370
scoreboard players set #up cs -200
execute if score @s cs_went matches 1 at @s rotated ~0 0 run return run function combat-step1:fight/throw
execute if score @s cs_went matches 9 at @s rotated ~45 0 run return run function combat-step1:fight/throw
execute if score @s cs_went matches 8 at @s rotated ~90 0 run return run function combat-step1:fight/throw
execute if score @s cs_went matches 10 at @s rotated ~135 0 run return run function combat-step1:fight/throw
execute if score @s cs_went matches 2 at @s rotated ~180 0 run return run function combat-step1:fight/throw
execute if score @s cs_went matches 6 at @s rotated ~-135 0 run return run function combat-step1:fight/throw
execute if score @s cs_went matches 4 at @s rotated ~-90 0 run return run function combat-step1:fight/throw
execute if score @s cs_went matches 5 at @s rotated ~-45 0 run return run function combat-step1:fight/throw
execute at @s rotated ~180 0 run function combat-step1:fight/throw
