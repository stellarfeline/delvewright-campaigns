execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:item.armor.equip_netherite hostile @a ~ ~1 ~ 1.3 0.9
execute if score #t kd matches 1..14 run function {{own:knight/turn_9_0}}
execute if score #t kd matches 1..14 run execute at @a[tag=kd_prey,limit=1] run tp @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] ~ ~ ~
execute if score #t kd matches 1..14 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] run tp @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] ~ 64 ~
execute if score #t kd matches 14 run function {{own:knight/leap_far}}
execute if score #t kd matches 3 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] rotated 0 0 run function {{own:knight/ring/leap}}
execute if score #t kd matches 6 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] rotated 0 0 run function {{own:knight/ring/leap}}
execute if score #t kd matches 9 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] rotated 0 0 run function {{own:knight/ring/leap}}
execute if score #t kd matches 12 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] rotated 0 0 run function {{own:knight/ring/leap}}
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] rotated 0 0 run function {{own:knight/ring/leap}}
execute if score #t kd matches 18 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] rotated 0 0 run function {{own:knight/ring/leap}}
execute if score #t kd matches 21 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] rotated 0 0 run function {{own:knight/ring/leap}}
execute if score #t kd matches 24 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] rotated 0 0 run function {{own:knight/ring/leap}}
execute if score #t kd matches 27 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] rotated 0 0 run function {{own:knight/ring/leap}}
execute if score #t kd matches 30 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] rotated 0 0 run function {{own:knight/ring/leap}}
execute if score #t kd matches 19..30 run function {{own:knight/leap_step}}
execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_1}}
execute if score #t kd matches 2 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_2}}
execute if score #t kd matches 3 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_3}}
execute if score #t kd matches 4 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_4}}
execute if score #t kd matches 5 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_5}}
execute if score #t kd matches 6 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_6}}
execute if score #t kd matches 7 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_7}}
execute if score #t kd matches 8 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_8}}
execute if score #t kd matches 9 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_9}}
execute if score #t kd matches 10 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_10}}
execute if score #t kd matches 11 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_11}}
execute if score #t kd matches 12 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_12}}
execute if score #t kd matches 13 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_13}}
execute if score #t kd matches 14 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_14}}
execute if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_15}}
execute if score #t kd matches 16 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_16}}
execute if score #t kd matches 17 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_17}}
execute if score #t kd matches 18 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_18}}
execute if score #t kd matches 19 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_19}}
execute if score #t kd matches 20 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_20}}
execute if score #t kd matches 21 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_21}}
execute if score #t kd matches 22 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_22}}
execute if score #t kd matches 23 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_23}}
execute if score #t kd matches 24 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_24}}
execute if score #t kd matches 25 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_25}}
execute if score #t kd matches 26 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_26}}
execute if score #t kd matches 27 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_27}}
execute if score #t kd matches 28 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_28}}
execute if score #t kd matches 29 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_29}}
execute if score #t kd matches 30 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_30}}
execute if score #t kd matches 31 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_31}}
execute if score #t kd matches 32 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_32}}
execute if score #t kd matches 33 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_33}}
execute if score #t kd matches 34 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_34}}
execute if score #t kd matches 35 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_35}}
execute if score #t kd matches 36 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_36}}
execute if score #t kd matches 37 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_37}}
execute if score #t kd matches 38 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_38}}
execute if score #t kd matches 39 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_39}}
execute if score #t kd matches 40 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_40}}
execute if score #t kd matches 41 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_41}}
execute if score #t kd matches 42 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_42}}
execute if score #t kd matches 43 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_43}}
execute if score #t kd matches 44 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_44}}
execute if score #t kd matches 45 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_45}}
execute if score #t kd matches 46 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_46}}
execute if score #t kd matches 47 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_47}}
execute if score #t kd matches 48 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_48}}
execute if score #t kd matches 49 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_49}}
execute if score #t kd matches 50 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_50}}
execute if score #t kd matches 51 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_51}}
execute if score #t kd matches 52 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_52}}
execute if score #t kd matches 53 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_53}}
execute if score #t kd matches 54 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_54}}
execute if score #t kd matches 55 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_55}}
execute if score #t kd matches 56 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_56}}
execute if score #t kd matches 57 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_57}}
execute if score #t kd matches 58 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_58}}
execute if score #t kd matches 59 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_59}}
execute if score #t kd matches 60 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_60}}
execute if score #t kd matches 61 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_61}}
execute if score #t kd matches 62 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_62}}
execute if score #t kd matches 63 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_63}}
execute if score #t kd matches 64 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run function {{own:knight/pose/leap_64}}
execute if score #t kd matches 19 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.player.attack.sweep hostile @a ~ ~1 ~ 1.5 0.5
execute if score #t kd matches 32 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.generic.explode hostile @a ~ ~1 ~ 0.7 0.9
execute if score #t kd matches 32 run execute at @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary] run function {{own:knight/leap_lands}}
execute if score #t kd matches 64 run function {{own:knight/go/walk}}
