execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=..8] run scoreboard players set #far kd 0
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] unless entity @a[tag=kd_prey,limit=1,distance=..8] run scoreboard players set #far kd 1
execute if score #far kd matches 1 run function {{own:knight/turn_5_0}}
execute if score #far kd matches 0 run function {{own:knight/turn_5_m35}}
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] unless entity @a[tag=kd_prey,limit=1,distance=..2.1] run execute as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.23
function {{own:knight/loop/canter}}
scoreboard players operation #c kd = #t kd
scoreboard players set #n kd 7
scoreboard players operation #c kd %= #n kd
execute if score #c kd matches 0 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~1 ~ 0.8 0.95
execute if score #blows kd matches 3.. run return run function {{own:knight/go/ride_off}}
execute if score #again kd matches ..0 if score #off kd matches -500..500 at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] unless entity @a[tag=kd_prey,limit=1,distance=..10] run return run function {{own:knight/go/charge_wind}}
execute if score #off kd matches -450..450 at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=..3.5] run return run function {{own:knight/pick_near}}
execute unless score #off kd matches -1100..1100 at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_prey,limit=1,distance=..3] run function {{own:knight/behind}}
