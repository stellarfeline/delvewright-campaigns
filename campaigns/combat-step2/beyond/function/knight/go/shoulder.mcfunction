scoreboard players set #state kd 16
scoreboard players set #t kd 0
tag @a remove kd_hit
scoreboard players set #reared kd 0
scoreboard players set #low kd 0
execute if score #side kd matches 0.. run scoreboard players set #low kd 1
function {{own:knight/light/hold}}
