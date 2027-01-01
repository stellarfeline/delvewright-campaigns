execute if score #t kd matches 12..45 if score #drink kd matches 1 run scoreboard players set #t kd 46
execute if score #t kd matches 1..46 run function {{own:knight/turn_5_180}}
execute if score #t kd matches 1..46 run execute as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.4
execute if score #t kd matches 47..74 run function {{own:knight/turn_9_0}}
execute if score #t kd matches 47..74 run execute as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.17
function {{own:knight/loop/canter}}
scoreboard players operation #c kd = #t kd
scoreboard players set #n kd 5
scoreboard players operation #c kd %= #n kd
execute if score #c kd matches 0 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~1 ~ 1 1.05
execute if score #t kd matches 74.. at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=..12] run return run function {{own:knight/go/ride}}
execute if score #t kd matches 74 run function {{own:knight/go/charge_wind}}
