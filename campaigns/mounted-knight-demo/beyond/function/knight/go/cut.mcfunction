scoreboard players set #state kd 13
scoreboard players set #t kd 0
tag @a remove kd_hit
scoreboard players set #reared kd 0
scoreboard players set #low kd 0
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=..2.6] run scoreboard players set #low kd 1
function {{own:knight/light/hold}}
