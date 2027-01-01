execute if score #t kd matches 1..19 run function {{own:knight/turn_7_0}}
execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_1}}
execute if score #t kd matches 2 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_2}}
execute if score #t kd matches 3 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_3}}
execute if score #t kd matches 4 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_4}}
execute if score #t kd matches 5 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_5}}
execute if score #t kd matches 6 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_6}}
execute if score #t kd matches 7 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_7}}
execute if score #t kd matches 8 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_8}}
execute if score #t kd matches 9 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_9}}
execute if score #t kd matches 10 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_10}}
execute if score #t kd matches 11 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_11}}
execute if score #t kd matches 12 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_12}}
execute if score #t kd matches 13 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_13}}
execute if score #t kd matches 14 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_14}}
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_15}}
execute if score #t kd matches 16 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_16}}
execute if score #t kd matches 17 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_17}}
execute if score #t kd matches 18 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_18}}
execute if score #t kd matches 19 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_19}}
execute if score #t kd matches 20 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_20}}
execute if score #t kd matches 21 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_21}}
execute if score #t kd matches 22 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_22}}
execute if score #t kd matches 23 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_23}}
execute if score #t kd matches 24 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_24}}
execute if score #t kd matches 25 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_25}}
execute if score #t kd matches 26 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_26}}
execute if score #t kd matches 27 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_27}}
execute if score #t kd matches 28 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/charge_wind_28}}
execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.angry hostile @a ~ ~1 ~ 1.6 1
execute if score #t kd matches 1..4 run function {{own:knight/ghost/home}}
execute if score #t kd matches 5 run function {{own:knight/ghost/seen}}
execute if score #t kd matches 5 run function {{own:knight/ghost/part_0}}
execute if score #t kd matches 6 run function {{own:knight/ghost/part_1}}
execute if score #t kd matches 7 run function {{own:knight/ghost/part_2}}
execute if score #t kd matches 8 run function {{own:knight/ghost/part_3}}
execute if score #t kd matches 9 run function {{own:knight/ghost/part_4}}
execute if score #t kd matches 10 run function {{own:knight/ghost/part_5}}
execute if score #t kd matches 11 run function {{own:knight/ghost/part_6}}
execute if score #t kd matches 12 run function {{own:knight/ghost/part_7}}
execute if score #t kd matches 13 run function {{own:knight/ghost/part_8}}
execute if score #t kd matches 14 run function {{own:knight/ghost/part_9}}
execute if score #t kd matches 15..999 run function {{own:knight/ghost/ride}}
execute if score #t kd matches 8 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.breathe hostile @a ~ ~1 ~ 1.6 0.7
execute if score #t kd matches 12 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.step hostile @a ~ ~1 ~ 1.4 0.6
execute if score #t kd matches 12 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run particle minecraft:block{block_state:"minecraft:dirt"} ^ ^0.1 ^1.2 0.3 0.05 0.3 0 12
execute if score #t kd matches 17 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.step hostile @a ~ ~1 ~ 1.4 0.6
execute if score #t kd matches 17 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run particle minecraft:block{block_state:"minecraft:dirt"} ^ ^0.1 ^1.2 0.3 0.05 0.3 0 12
execute if score #t kd matches 22 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.step hostile @a ~ ~1 ~ 1.4 0.6
execute if score #t kd matches 22 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run particle minecraft:block{block_state:"minecraft:dirt"} ^ ^0.1 ^1.2 0.3 0.05 0.3 0 12
execute if score #t kd matches 19 run execute at @a[tag=kd_prey,limit=1] run tp @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] ~ ~ ~
execute if score #t kd matches 28 run function {{own:knight/go/charge_run}}
