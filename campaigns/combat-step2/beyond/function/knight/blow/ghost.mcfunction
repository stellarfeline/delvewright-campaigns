tag @s add kd_ghosted
execute if score @s cs_safe matches 1 run return run function combat-step2:fight/dodged
scoreboard players set #tired kd 0
execute if score @s cs_mode matches 0 if score @s cs_stam matches ..25 run scoreboard players set #tired kd 1
execute if score @s cs_mode matches 1 run scoreboard players operation #tired kd = @s kd_tired
scoreboard players set @s kd_block 0
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] positioned ^ ^ ^-6 run tp @e[type=minecraft:armor_stand,tag=kd_fist,limit=1,sort=arbitrary] ~ ~-20 ~
item replace entity @e[type=minecraft:armor_stand,tag=kd_fist,limit=1,sort=arbitrary] weapon.mainhand with minecraft:stick
execute if score #tired kd matches 1.. run item replace entity @e[type=minecraft:armor_stand,tag=kd_fist,limit=1,sort=arbitrary] weapon.mainhand with minecraft:stick[minecraft:weapon={disable_blocking_for_seconds:5}]
execute store success score #through kd run damage @s 9 minecraft:mob_attack by @e[type=minecraft:armor_stand,tag=kd_fist,limit=1,sort=arbitrary]
execute if score @s kd_block matches 1.. run return run function {{own:knight/blow/ghost_held}}
execute if score #through kd matches 0 run return 0
scoreboard players add #hit_ghost kd 1
execute at @s run playsound minecraft:entity.player.attack.strong hostile @a ~ ~1 ~ 1 0.8
execute at @s run particle minecraft:crit ~ ~0.8 ~ 0.3 0.3 0.3 0.4 9
execute if entity @s[nbt={Health:0f}] run return 0
scoreboard players set #stagger kd 9
execute unless score @s kd_stag matches ..-1 unless score @s kd_stag matches 1.. run function combat-step2:fight/shaken/20
scoreboard players set #along kd 300
scoreboard players set #up kd 0
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] positioned ^ ^ ^-6 run function {{own:knight/throw}}
