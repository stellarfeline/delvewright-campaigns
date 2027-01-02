scoreboard players operation #c kd = #t kd
scoreboard players set #n kd 12
scoreboard players operation #c kd %= #n kd
execute if score #c kd matches 0 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_0}}
execute if score #c kd matches 1 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_1}}
execute if score #c kd matches 2 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_2}}
execute if score #c kd matches 3 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_3}}
execute if score #c kd matches 4 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_4}}
execute if score #c kd matches 5 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_5}}
execute if score #c kd matches 6 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_6}}
execute if score #c kd matches 7 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_7}}
execute if score #c kd matches 8 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_8}}
execute if score #c kd matches 9 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_9}}
execute if score #c kd matches 10 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_10}}
execute if score #c kd matches 11 run return run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/canter_11}}
