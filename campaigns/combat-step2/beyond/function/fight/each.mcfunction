scoreboard players add @s cs_poise 0
scoreboard players add @s cs_poise_t 0
scoreboard players add @s cs_tough 0
scoreboard players add @s cs_set 0
scoreboard players add @s cs_refill 0
execute if score #second cs matches 0 if score @s cs_set matches 1.. unless items entity @s armor.chest * run function combat-step2:fight/dressed
scoreboard players add @s cs_poise_t 1
execute if score @s cs_poise_t matches 80.. run scoreboard players operation @s cs_poise = @s cs_tough
function combat-step2:fight/turn
