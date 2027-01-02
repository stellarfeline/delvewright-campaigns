scoreboard players operation #c kd = #t kd
scoreboard players set #n kd 6
scoreboard players operation #c kd %= #n kd
execute if score #c kd matches 0 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_0}}
execute if score #c kd matches 1 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_1}}
execute if score #c kd matches 2 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_2}}
execute if score #c kd matches 3 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_3}}
execute if score #c kd matches 4 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_4}}
execute if score #c kd matches 5 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_5}}
