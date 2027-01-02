scoreboard players operation #by kd = #tip kd
scoreboard players set #tip kd 0
execute if score #open kd matches 1 run return 0
execute if score #sure kd matches 1.. run return 0
execute if score #state kd matches 0 run return 0
execute if score #state kd matches 17 run return 0
execute if score #state kd matches 28 run return 0
scoreboard players operation #bal kd += #by kd
scoreboard players set #bal_t kd 0
execute if score #bal kd matches 100.. run return run function {{own:knight/balance/lost}}
