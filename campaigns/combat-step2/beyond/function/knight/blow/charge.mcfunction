tag @s add kd_hit
execute if score @s cs_safe matches 1 run return run function combat-step2:fight/dodged
tag @s add kd_ghosted
scoreboard players set #tired kd 0
scoreboard players set @s kd_block 0
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] positioned ^ ^ ^-6 run tp @e[type=minecraft:armor_stand,tag=kd_fist,limit=1,sort=arbitrary] ~ ~-20 ~
item replace entity @e[type=minecraft:armor_stand,tag=kd_fist,limit=1,sort=arbitrary] weapon.mainhand with minecraft:stick[minecraft:weapon={disable_blocking_for_seconds:5}]
execute store success score #through kd run damage @s 17 minecraft:mob_attack_no_aggro by @e[type=minecraft:armor_stand,tag=kd_fist,limit=1,sort=arbitrary]
execute if score @s kd_block matches 1.. run return run function {{own:knight/blow/charge_held}}
execute if score #through kd matches 0 run return 0
scoreboard players add #hit_charge kd 1
execute at @s run playsound minecraft:entity.player.attack.crit hostile @a ~ ~1 ~ 1 0.8
execute at @s run particle minecraft:crit ~ ~0.8 ~ 0.3 0.3 0.3 0.4 17
execute if entity @s[nbt={Health:0f}] run return 0
scoreboard players set #stagger kd 18
execute unless score @s kd_stag matches ..-1 unless score @s kd_stag matches 1.. run function combat-step2:fight/shaken/99
scoreboard players set #along kd 1050
scoreboard players set #up kd 120
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] positioned ^ ^ ^-6 run function {{own:knight/throw}}
