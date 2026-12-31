schedule function {{own:knight/tick}} 1t
execute unless entity @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run return 0
scoreboard players add #tick kd 1
scoreboard players set @a kd_wound 0
scoreboard players add @a kd_high 0
scoreboard players add @a kd_guard 0
tag @a remove kd_live
execute at @e[type=minecraft:marker,tag=kd_beat,limit=1,sort=arbitrary] run tag @a[gamemode=adventure,distance=..50] add kd_live
execute positioned {{pos:anchor/node-camp}} run tag @a[distance=..11] remove kd_live
execute as @a[tag=kd_live] if data entity @s {Health:0.0f} run scoreboard players set #fell kd 1
execute as @a[tag=kd_live] if data entity @s {Health:0.0f} run tag @s remove kd_live
execute if entity @a[tag=kd_live] run scoreboard players set #fell kd 0
execute as @a[tag=kd_live] store result score @s kd_high run data get entity @s Pos[1] 100
scoreboard players remove @a[tag=kd_live] kd_high 6400
execute if entity @a[tag=kd_live] run scoreboard players set #lost kd 0
execute unless entity @a[tag=kd_live] run scoreboard players add #lost kd 1
execute if score #state kd matches 1..15 if score #lost kd matches 100.. run return run function {{own:knight/fresh}}
execute if score #state kd matches 1..15 if score #fell kd matches 1 if score #lost kd matches 20.. run return run function {{own:knight/fresh}}
tag @a[tag=kd_prey,tag=!kd_live] remove kd_prey
execute if score #state kd matches 2 run tag @a remove kd_prey
execute if score #state kd matches 12 run tag @a remove kd_prey
execute unless entity @a[tag=kd_prey] at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tag @a[tag=kd_live,limit=1,sort=nearest] add kd_prey
execute if score #state kd matches 0..15 run function {{own:knight/wounds}}
scoreboard players remove #again kd 1
scoreboard players remove #leapt kd 1
scoreboard players add #t kd 1
function {{own:knight/act}}
function {{own:knight/place}}
bossbar set mounted-knight-demo:knight players @a[tag=kd_live]
