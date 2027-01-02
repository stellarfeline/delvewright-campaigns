execute unless items entity @s hotbar.0 *[minecraft:custom_data~{cs_plain:1b}] run function combat-step2:fight/outfit
scoreboard players remove @s[scores={cs_worn=1..}] cs_worn 1
execute if score @s cs_worn matches 1 run item replace entity @s saddle with minecraft:air
execute if score @s cs_act matches 1.. run function combat-step2:fight/free
execute if score @s cs_bar matches 1.. run function combat-step2:fight/no_bar
function combat-step2:fight/sips
scoreboard players remove @s cs_say 1
execute if score @s cs_say matches ..0 run function combat-step2:fight/status
