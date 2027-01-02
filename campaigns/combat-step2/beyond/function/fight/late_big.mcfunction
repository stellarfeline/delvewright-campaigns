scoreboard players operation #own cs = @s cs_own
scoreboard players add @s cs_stam 18
function combat-step2:fight/begin_big
scoreboard players operation @s cs_own = #own cs
