execute if score @s cs_stam matches ..0 run return run function combat-step2:fight/spent_blow
scoreboard players set @s cs_ran 0
execute if score @s cs_dir matches 1 run scoreboard players set @s cs_ran 1
execute if score @s cs_dir matches 5 run scoreboard players set @s cs_ran 1
execute if score @s cs_dir matches 9 run scoreboard players set @s cs_ran 1
function combat-step2:fight/start/big
