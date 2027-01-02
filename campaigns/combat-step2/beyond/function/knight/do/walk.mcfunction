function {{own:knight/turn_14_0}}
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=3.4..] run execute as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.27
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=1.8..3.4] run execute as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.17
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=3.4..] run function {{own:knight/loop/run}}
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] unless entity @a[tag=kd_prey,limit=1,distance=3.4..] run function {{own:knight/loop/walk}}
scoreboard players operation #c kd = #t kd
scoreboard players set #n kd 10
scoreboard players operation #c kd %= #n kd
execute if score #c kd matches 0 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:item.armor.equip_chain hostile @a ~ ~1 ~ 0.8 0.7
execute if score #drink kd matches 1 run scoreboard players set #leapt kd 0
execute if score #leapt kd matches ..0 if score #off kd matches -300..300 at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=5..12] run return run function {{own:knight/go/leap}}
scoreboard players set #from kd 0
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=..2] run return run function {{own:knight/pick_foot_hug}}
execute if score #off kd matches -400..400 at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=..4] run function {{own:knight/pick_foot}}
