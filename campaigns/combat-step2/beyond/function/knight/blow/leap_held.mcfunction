scoreboard players add #held_leap kd 1
scoreboard players set @s kd_tired 0
execute at @s rotated ~ 0 run particle minecraft:crit ^ ^1.2 ^0.6 0.2 0.3 0.2 0.3 12
scoreboard players set #stagger kd 10
execute if score @s cs_mode matches 0 run function combat-step2:fight/stopped/broken
execute if score #through kd matches 1 unless score @s kd_stag matches ..-1 unless score @s kd_stag matches 1.. run function {{own:knight/stagger}}
scoreboard players set #along kd 200
scoreboard players set #up kd 40
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] facing entity @s feet run function {{own:knight/throw}}
