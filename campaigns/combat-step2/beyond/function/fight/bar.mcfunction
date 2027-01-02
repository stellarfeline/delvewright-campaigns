execute if score @s cs_stam = @s cs_bar run return 0
scoreboard players operation @s cs_bar = @s cs_stam
xp set @s 129 levels
scoreboard players operation #bar cs = @s cs_stam
scoreboard players operation #bar cs *= #1000 cs
scoreboard players set #full cs 100
scoreboard players operation #bar cs /= #full cs
function combat-step2:fight/bar_set
xp set @s 0 levels
