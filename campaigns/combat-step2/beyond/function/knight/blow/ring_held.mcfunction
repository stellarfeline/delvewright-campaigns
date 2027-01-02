scoreboard players add #held_ring kd 1
scoreboard players set @s kd_tired 0
execute at @s rotated ~ 0 run particle minecraft:crit ^ ^1.2 ^0.6 0.2 0.3 0.2 0.3 6
scoreboard players set #stagger kd 10
execute if score @s cs_mode matches 0 run function combat-step2:fight/stopped/broken
execute if score #through kd matches 1 unless score @s kd_stag matches ..-1 unless score @s kd_stag matches 1.. run function {{own:knight/stagger}}
scoreboard players set #along kd 300
scoreboard players set #up kd 200
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^1.2 facing entity @s feet run function {{own:knight/throw}}
