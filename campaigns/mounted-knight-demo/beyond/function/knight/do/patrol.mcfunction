execute as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.11 ~0.4848 0
function {{own:knight/loop/amble}}
scoreboard players operation #c kd = #t kd
scoreboard players set #n kd 14
scoreboard players operation #c kd %= #n kd
execute if score #c kd matches 0 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~1 ~ 0.5 0.7
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_live,distance=..22] run return run function {{own:knight/go/notice}}
execute if score #wound kd matches 1.. run function {{own:knight/go/notice}}
