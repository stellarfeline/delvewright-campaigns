function {{own:knight/turn_5_180}}
execute as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.4
function {{own:knight/loop/canter}}
scoreboard players operation #c kd = #t kd
scoreboard players set #n kd 5
scoreboard players operation #c kd %= #n kd
execute if score #c kd matches 0 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~1 ~ 1 1.05
execute if score #t kd matches 46 run function {{own:knight/go/ride}}
