execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.breathe hostile @a ~ ~1 ~ 2 0.6
execute if score #t kd matches 1 run damage @e[type=minecraft:horse,tag=kd_rearer,limit=1,sort=arbitrary] 2 minecraft:generic
execute if score #t kd matches 10 run function {{own:knight/up/rearer_20}}
execute if score #t kd matches 10 run attribute @e[type=minecraft:horse,tag=kd_rearer,limit=1,sort=arbitrary] minecraft:scale base set 1.3
execute if score #t kd matches 10 run attribute @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] minecraft:scale base set 0.0625
execute if score #t kd matches 10 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.angry hostile @a ~ ~1 ~ 2 0.7
execute if score #t kd matches 58 run attribute @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] minecraft:scale base set 1.3
execute if score #t kd matches 58 run attribute @e[type=minecraft:horse,tag=kd_rearer,limit=1,sort=arbitrary] minecraft:scale base set 0.0625
execute if score #t kd matches 2 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/reach}}
execute if score #t kd matches 5 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/reach}}
execute if score #t kd matches 8 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/reach}}
execute if score #t kd matches 11 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/reach}}
execute if score #t kd matches 14 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/reach}}
execute if score #t kd matches 17 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/reach}}
execute if score #t kd matches 20 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/reach}}
execute if score #t kd matches 23 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/reach}}
execute if score #t kd matches 26 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/reach}}
execute if score #t kd matches 29 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/reach}}
execute if score #t kd matches 32 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/reach}}
execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_1}}
execute if score #t kd matches 2 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_2}}
execute if score #t kd matches 3 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_3}}
execute if score #t kd matches 4 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_4}}
execute if score #t kd matches 5 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_5}}
execute if score #t kd matches 6 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_6}}
execute if score #t kd matches 7 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_7}}
execute if score #t kd matches 8 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_8}}
execute if score #t kd matches 9 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_9}}
execute if score #t kd matches 10 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_10}}
execute if score #t kd matches 11 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_11}}
execute if score #t kd matches 12 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_12}}
execute if score #t kd matches 13 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_13}}
execute if score #t kd matches 14 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_14}}
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_15}}
execute if score #t kd matches 16 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_16}}
execute if score #t kd matches 17 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_17}}
execute if score #t kd matches 18 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_18}}
execute if score #t kd matches 19 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_19}}
execute if score #t kd matches 20 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_20}}
execute if score #t kd matches 21 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_21}}
execute if score #t kd matches 22 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_22}}
execute if score #t kd matches 23 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_23}}
execute if score #t kd matches 24 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_24}}
execute if score #t kd matches 25 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_25}}
execute if score #t kd matches 26 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_26}}
execute if score #t kd matches 27 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_27}}
execute if score #t kd matches 28 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_28}}
execute if score #t kd matches 29 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_29}}
execute if score #t kd matches 30 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_30}}
execute if score #t kd matches 31 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_31}}
execute if score #t kd matches 32 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_32}}
execute if score #t kd matches 33 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_33}}
execute if score #t kd matches 34 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_34}}
execute if score #t kd matches 35 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_35}}
execute if score #t kd matches 36 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_36}}
execute if score #t kd matches 37 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_37}}
execute if score #t kd matches 38 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_38}}
execute if score #t kd matches 39 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_39}}
execute if score #t kd matches 40 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_40}}
execute if score #t kd matches 41 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_41}}
execute if score #t kd matches 42 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_42}}
execute if score #t kd matches 43 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_43}}
execute if score #t kd matches 44 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_44}}
execute if score #t kd matches 45 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_45}}
execute if score #t kd matches 46 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_46}}
execute if score #t kd matches 47 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_47}}
execute if score #t kd matches 48 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_48}}
execute if score #t kd matches 49 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_49}}
execute if score #t kd matches 50 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_50}}
execute if score #t kd matches 51 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_51}}
execute if score #t kd matches 52 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_52}}
execute if score #t kd matches 53 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_53}}
execute if score #t kd matches 54 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_54}}
execute if score #t kd matches 55 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_55}}
execute if score #t kd matches 56 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_56}}
execute if score #t kd matches 57 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_57}}
execute if score #t kd matches 58 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_58}}
execute if score #t kd matches 59 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_59}}
execute if score #t kd matches 60 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/rear_60}}
execute if score #t kd matches 34 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.generic.explode hostile @a ~ ~1 ~ 0.7 0.7
execute if score #t kd matches 34 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.land hostile @a ~ ~1 ~ 2 0.5
execute if score #t kd matches 34 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/go_34}}
execute if score #t kd matches 35 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/go_35}}
execute if score #t kd matches 36 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/go_36}}
execute if score #t kd matches 37 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/go_37}}
execute if score #t kd matches 38 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/go_38}}
execute if score #t kd matches 39 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/go_39}}
execute if score #t kd matches 40 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/go_40}}
execute if score #t kd matches 41 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/go_41}}
execute if score #t kd matches 42 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/go_42}}
execute if score #t kd matches 43 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/go_43}}
execute if score #t kd matches 44 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 rotated 0 0 run function {{own:knight/ring/go_44}}
execute if score #t kd matches 60 run function {{own:knight/go/ride}}
