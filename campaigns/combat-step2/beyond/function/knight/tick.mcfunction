schedule function {{own:knight/tick}} 1t
execute unless entity @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run return 0
scoreboard players add #tick kd 1
scoreboard players add @a kd_high 0
function {{own:knight/players}}
function {{own:knight/camp_clicks}}
scoreboard players operation #c kd = #tick kd
scoreboard players set #n kd 40
scoreboard players operation #c kd %= #n kd
execute if score #c kd matches 0 run function {{own:knight/lawn}}
tag @a remove kd_live
tag @a[gamemode=adventure] add kd_live
execute positioned {{pos:anchor/node-camp}} run tag @a[distance=..11] remove kd_live
execute as @a[tag=kd_live] if data entity @s {Health:0.0f} run scoreboard players set #fell kd 1
execute as @a[tag=kd_live] if data entity @s {Health:0.0f} run tag @s remove kd_live
execute if entity @a[tag=kd_live] run scoreboard players set #fell kd 0
execute as @a[tag=kd_live] store result score @s kd_high run data get entity @s Pos[1] 100
scoreboard players remove @a[tag=kd_live] kd_high 6400
execute if entity @a[tag=kd_live] run scoreboard players set #lost kd 0
execute unless entity @a[tag=kd_live] run scoreboard players add #lost kd 1
execute if score #state kd matches 1..27 if score #lost kd matches 100.. run return run function {{own:knight/fresh}}
execute if score #state kd matches 1..27 if score #fell kd matches 1 if score #lost kd matches 20.. run return run function {{own:knight/fresh}}
scoreboard players add #gone kd 1
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] if entity @a[tag=kd_live,distance=..64] run scoreboard players set #gone kd 0
execute if score #state kd matches 1..27 if score #gone kd matches 500.. run return run function {{own:knight/fresh}}
tag @a[tag=kd_prey,tag=!kd_live] remove kd_prey
execute if score #state kd matches 2 run tag @a remove kd_prey
execute if score #state kd matches 18 run tag @a remove kd_prey
execute unless entity @a[tag=kd_prey] at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tag @a[tag=kd_live,limit=1,sort=nearest] add kd_prey
execute if score #state kd matches 0..27 run function {{own:knight/wounds}}
scoreboard players set #drink kd 0
execute if entity @a[tag=kd_prey,scores={kd_drink=1..}] run scoreboard players set #drink kd 1
execute if score #ghosts kd matches 1.. run function {{own:knight/ghosts_leave}}
scoreboard players remove #again kd 1
scoreboard players remove #leapt kd 1
scoreboard players add #t kd 1
function {{own:knight/act}}
function {{own:knight/place}}
bossbar set combat-step2:knight players @a[tag=kd_live]
bossbar set combat-step2:balance players @a[tag=kd_live]
execute if score #state kd matches 1..27 run bossbar set combat-step2:balance visible true
execute unless score #state kd matches 1..27 run bossbar set combat-step2:balance visible false
