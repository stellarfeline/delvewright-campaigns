tag @s add kd_hit
scoreboard players set @s kd_block 0
scoreboard players operation #tired kd = @s kd_tired
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] run tp @e[type=minecraft:armor_stand,tag=kd_fist,limit=1,sort=arbitrary] ~ ~-20 ~
item replace entity @e[type=minecraft:armor_stand,tag=kd_fist,limit=1,sort=arbitrary] weapon.mainhand with minecraft:stick[minecraft:weapon={disable_blocking_for_seconds:5}]
execute store success score #through kd run damage @s 12 minecraft:mob_attack_no_aggro by @e[type=minecraft:armor_stand,tag=kd_fist,limit=1,sort=arbitrary]
execute if score @s kd_block matches 1.. run return run function {{own:knight/blow/kick_held}}
execute if score #through kd matches 0 run return 0
scoreboard players add #hit_kick kd 1
execute at @s run playsound minecraft:entity.player.attack.crit hostile @a ~ ~1 ~ 1 0.8
execute at @s run particle minecraft:crit ~ ~0.8 ~ 0.3 0.3 0.3 0.4 12
execute if entity @s[nbt={Health:0f}] run return 0
scoreboard players set #stagger kd 14
execute unless score @s kd_stag matches ..-1 unless score @s kd_stag matches 1.. run function {{own:knight/stagger}}
scoreboard players set #along kd 600
scoreboard players set #up kd 50
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] rotated ~180 0 run function {{own:knight/throw}}
