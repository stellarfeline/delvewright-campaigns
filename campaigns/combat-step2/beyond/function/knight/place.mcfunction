execute if score #state kd matches 1..27 run bossbar set combat-step2:knight visible true
execute if score #thrown kd matches 0 at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tp @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] ~ ~ ~ ~ 0
execute if score #thrown kd matches 0 at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tp @e[type=minecraft:horse,tag=kd_rearer,limit=1,sort=arbitrary] ~ ~ ~ ~ 0
execute if score #thrown kd matches 0 run data modify entity @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] Health set value 1024f
execute if score #thrown kd matches 0 run data modify entity @e[type=minecraft:horse,tag=kd_rearer,limit=1,sort=arbitrary] Health set value 1024f
execute unless score #state kd matches 11 unless score #state kd matches 26 run data modify entity @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] EatingHaystack set value 0b
execute unless score #state kd matches 11 unless score #state kd matches 26 run data modify entity @e[type=minecraft:horse,tag=kd_rearer,limit=1,sort=arbitrary] EatingHaystack set value 0b
execute if score #open kd matches 1 unless score #state kd matches 26..27 run function {{own:knight/balance/found}}
execute if score #loose kd matches 1.. run function {{own:knight/horse_loose}}
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tp @e[tag=kd_barrel,type=!minecraft:player,limit=1,sort=arbitrary] ^0 ^0 ^0 ~ 0
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tp @e[tag=kd_neck,type=!minecraft:player,limit=1,sort=arbitrary] ^0 ^1.3 ^1.55 ~ 0
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tp @e[tag=kd_rump,type=!minecraft:player,limit=1,sort=arbitrary] ^0 ^0.8 ^-1.2 ~ 0
execute if score #thrown kd matches 0 at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tp @e[tag=kd_man,type=!minecraft:player,limit=1,sort=arbitrary] ^0 ^1.054 ^0 ~ 0
execute if score #thrown kd matches 1 at @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] run tp @e[tag=kd_man,type=!minecraft:player,limit=1,sort=arbitrary] ~ ~ ~ ~ 0
tp @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] @e[type=minecraft:marker,tag=kd_seen1,limit=1,sort=arbitrary]
tp @e[type=minecraft:marker,tag=kd_seen1,limit=1,sort=arbitrary] @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary]
