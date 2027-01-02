scoreboard players operation #cut cs = @s cs_wind
function combat-step2:fight/start/reel
execute if score #cut cs matches 1 run function combat-step2:fight/cut_off
