execute if score @s cs_hard matches 1 run return 0
scoreboard players remove @s cs_poise 12
scoreboard players set @s cs_poise_t 0
execute if score @s cs_poise matches 1.. run return 0
scoreboard players operation @s cs_poise = @s cs_tough
scoreboard players add #staggers cs 1
function combat-step2:knight/stagger
