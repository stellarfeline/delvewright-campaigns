execute if score #t kd matches 6 if score #wait kd matches 1.. run function {{own:knight/light/wait_7}}
execute if score #t kd matches 1..6 run function {{own:knight/turn_9_0}}
execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:item.armor.equip_chain hostile @a ~ ~1 ~ 1.6 1.7
execute if score #t kd matches 1 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.breathe hostile @a ~ ~1 ~ 1 1.7
execute if score #t kd matches 8 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.player.attack.sweep hostile @a ~ ~1 ~ 1.4 1.35
execute if score #low kd matches 1 run function {{own:knight/do/backcut_low}}
execute if score #low kd matches 0 run function {{own:knight/do/backcut_flat}}
execute if score #t kd matches 11 run scoreboard players set #from kd 2
execute if score #t kd matches 11 run execute if score #more kd matches 1.. at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=..4.6] run return run function {{own:knight/light/next}}
execute if score #links kd matches 0 if score #t kd matches 25 run return run function {{own:knight/go/ride}}
execute if score #t kd matches 38 run function {{own:knight/go/ride}}
execute if score #links kd matches 1.. if score #t kd matches 13 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.breathe hostile @a ~ ~1 ~ 1.3 0.6
