execute if entity @s[gamemode=!adventure] run return 0
scoreboard players add @s cs_clicks 1
scoreboard players set #pressed cs 0
execute at @s run function combat-step1:fight/point_at
execute if score #pressed cs matches 1 run return 0
scoreboard players set @s cs_want 1
scoreboard players set @s cs_want_t 7
scoreboard players set #direct cs 1
function combat-step1:fight/intent
scoreboard players set #direct cs 0
