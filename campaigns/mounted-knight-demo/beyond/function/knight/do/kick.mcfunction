execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.angry hostile @a ~ ~1 ~ 1.6 1.3
execute if score #t kd matches 1 run data modify entity @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] EatingHaystack set value 1b
execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_1}}
execute if score #t kd matches 2 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_2}}
execute if score #t kd matches 3 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_3}}
execute if score #t kd matches 4 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_4}}
execute if score #t kd matches 5 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_5}}
execute if score #t kd matches 6 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_6}}
execute if score #t kd matches 7 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_7}}
execute if score #t kd matches 8 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_8}}
execute if score #t kd matches 9 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_9}}
execute if score #t kd matches 10 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_10}}
execute if score #t kd matches 11 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_11}}
execute if score #t kd matches 12 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_12}}
execute if score #t kd matches 13 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_13}}
execute if score #t kd matches 14 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_14}}
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_15}}
execute if score #t kd matches 16 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_16}}
execute if score #t kd matches 17 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_17}}
execute if score #t kd matches 18 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_18}}
execute if score #t kd matches 19 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_19}}
execute if score #t kd matches 20 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_20}}
execute if score #t kd matches 21 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_21}}
execute if score #t kd matches 22 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_22}}
execute if score #t kd matches 23 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_23}}
execute if score #t kd matches 24 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_24}}
execute if score #t kd matches 25 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_25}}
execute if score #t kd matches 26 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_26}}
execute if score #t kd matches 27 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_27}}
execute if score #t kd matches 28 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_28}}
execute if score #t kd matches 29 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_29}}
execute if score #t kd matches 30 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/kick_30}}
execute if score #t kd matches 3 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.step_wood hostile @a ~ ~1 ~ 1.6 0.6
execute if score #t kd matches 3 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] run particle minecraft:block{block_state:"minecraft:dirt"} ^0.4 ^0.1 ^-1.5 0.2 0.05 0.2 0 10
execute if score #t kd matches 3 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] run particle minecraft:block{block_state:"minecraft:dirt"} ^-0.4 ^0.1 ^-1.5 0.2 0.05 0.2 0 10
execute if score #t kd matches 7 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.step_wood hostile @a ~ ~1 ~ 1.6 0.6
execute if score #t kd matches 7 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] run particle minecraft:block{block_state:"minecraft:dirt"} ^0.4 ^0.1 ^-1.5 0.2 0.05 0.2 0 10
execute if score #t kd matches 7 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] run particle minecraft:block{block_state:"minecraft:dirt"} ^-0.4 ^0.1 ^-1.5 0.2 0.05 0.2 0 10
execute if score #t kd matches 11 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.step_wood hostile @a ~ ~1 ~ 1.6 0.6
execute if score #t kd matches 11 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] run particle minecraft:block{block_state:"minecraft:dirt"} ^0.4 ^0.1 ^-1.5 0.2 0.05 0.2 0 10
execute if score #t kd matches 11 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] run particle minecraft:block{block_state:"minecraft:dirt"} ^-0.4 ^0.1 ^-1.5 0.2 0.05 0.2 0 10
execute if score #t kd matches 13 run data modify entity @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] EatingHaystack set value 0b
execute if score #t kd matches 13 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.player.attack.sweep hostile @a ~ ~1 ~ 1.6 0.5
execute if score #t kd matches 14 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] as @a[tag=kd_live,tag=!kd_hit,distance=..9] run function {{own:knight/hurt/kick_14}}
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] as @a[tag=kd_live,tag=!kd_hit,distance=..9] run function {{own:knight/hurt/kick_15}}
execute if score #t kd matches 16 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] as @a[tag=kd_live,tag=!kd_hit,distance=..9] run function {{own:knight/hurt/kick_16}}
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] run particle minecraft:sweep_attack ^0.5 ^0.7 ^-2.2 0 0 0 0 1
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] run particle minecraft:sweep_attack ^0.5 ^1.2 ^-3.3 0 0 0 0 1
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] run particle minecraft:sweep_attack ^-0.5 ^0.7 ^-2.2 0 0 0 0 1
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] run particle minecraft:sweep_attack ^-0.5 ^1.2 ^-3.3 0 0 0 0 1
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~1 ~ 2 0.6
execute if score #t kd matches 30 run function {{own:knight/go/ride}}
