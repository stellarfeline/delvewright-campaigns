execute if score #t kd matches 7 if score #wait kd matches 1.. run function {{own:knight/light/wait_8}}
execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.angry hostile @a ~ ~1 ~ 1.4 1.6
execute if score #t kd matches 9 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.land hostile @a ~ ~1 ~ 1.8 0.9
execute if score #t kd matches 9 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.player.attack.knockback hostile @a ~ ~1 ~ 1.2 0.8
execute if score #low kd matches 1 run function {{own:knight/do/shoulder_r}}
execute if score #low kd matches 0 run function {{own:knight/do/shoulder_l}}
execute if score #t kd matches 14 run scoreboard players set #from kd 0
execute if score #t kd matches 14 run execute if score #more kd matches 1.. at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=..4.6] run return run function {{own:knight/light/next}}
execute if score #links kd matches 0 if score #t kd matches 27 run return run function {{own:knight/go/ride}}
execute if score #t kd matches 40 run function {{own:knight/go/ride}}
execute if score #links kd matches 1.. if score #t kd matches 15 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.breathe hostile @a ~ ~1 ~ 1.3 0.6
