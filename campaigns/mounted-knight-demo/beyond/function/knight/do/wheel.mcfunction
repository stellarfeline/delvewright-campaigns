execute if score #t kd matches 1..6 run execute as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.425
execute if score #t kd matches 7..999 run execute as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.17
execute if score #t kd matches 7..999 run function {{own:knight/turn_3_0}}
execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_1}}
execute if score #t kd matches 2 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_2}}
execute if score #t kd matches 3 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_3}}
execute if score #t kd matches 4 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_4}}
execute if score #t kd matches 5 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_5}}
execute if score #t kd matches 6 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_6}}
execute if score #t kd matches 7 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_7}}
execute if score #t kd matches 8 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_8}}
execute if score #t kd matches 9 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_9}}
execute if score #t kd matches 10 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_10}}
execute if score #t kd matches 11 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_11}}
execute if score #t kd matches 12 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_12}}
execute if score #t kd matches 13 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_13}}
execute if score #t kd matches 14 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_14}}
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_15}}
execute if score #t kd matches 16 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_16}}
execute if score #t kd matches 17 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_17}}
execute if score #t kd matches 18 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/wheel_18}}
execute if score #t kd matches 19..999 run function {{own:knight/loop/amble}}
scoreboard players operation #c kd = #t kd
scoreboard players set #n kd 12
scoreboard players operation #c kd %= #n kd
execute if score #c kd matches 0 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~1 ~ 0.6 0.7
execute if score #t kd matches 16.. if score #drink kd matches 1 run return run function {{own:knight/go/ride}}
execute if score #t kd matches 44 run function {{own:knight/go/ride}}
