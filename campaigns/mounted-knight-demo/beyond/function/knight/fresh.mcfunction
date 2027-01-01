scoreboard objectives add kd dummy
scoreboard objectives add kd_high dummy
scoreboard objectives add kd_stag dummy
scoreboard objectives add kd_thrown dummy
scoreboard objectives add kd_drink dummy
scoreboard objectives add kd_tired dummy
scoreboard objectives add kd_set dummy
scoreboard objectives add kd_block minecraft.custom:minecraft.damage_blocked_by_shield
scoreboard players set #3600 kd 3600
scoreboard players set #1000 kd 1000
scoreboard players set #-1 kd -1
scoreboard players set #drag kd 546
scoreboard players set #unit kd 20000
scoreboard players add #fresh kd 1
scoreboard players add #lawn kd 0
function {{own:knight/lawn}}
function {{own:knight/camp}}
execute store result score #n kd if entity @e[tag=kd,type=!minecraft:player]
execute unless score #n kd matches 28 run function {{own:knight/make}}
attribute @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] minecraft:scale base set 1.3
attribute @e[type=minecraft:horse,tag=kd_rearer,limit=1,sort=arbitrary] minecraft:scale base set 0.0625
execute positioned {{pos:anchor/node-camp}} run tp @e[type=minecraft:marker,tag=kd_beat,limit=1,sort=arbitrary] ~ ~ ~50 0 0
execute at @e[type=minecraft:marker,tag=kd_beat,limit=1,sort=arbitrary] run tp @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] ~13 ~ ~ 0 0
tp @e[type=minecraft:marker,tag=kd_seen1,limit=1,sort=arbitrary] @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary]
tp @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary]
tag @a remove kd_hit
tag @a remove kd_prey
tag @a remove kd_live
tag @a remove kd_ghosted
execute positioned {{pos:anchor/node-field}} run tp @e[tag=kd_ghost,type=!minecraft:player] ~ ~-30 ~
function {{own:knight/ghost/gone}}
scoreboard players set #state kd 0
scoreboard players set #t kd 0
scoreboard players set #blows kd 0
scoreboard players set #again kd 0
scoreboard players set #leapt kd 0
scoreboard players set #lost kd 0
scoreboard players set #fell kd 0
scoreboard players set #from kd 0
scoreboard players set #more kd 0
scoreboard players set #links kd 0
scoreboard players set #ending kd 0
scoreboard players set #wait kd 0
scoreboard players set #drink kd 0
scoreboard players set #gone kd 0
scoreboard players set #ghosts kd 0
scoreboard players set #reared kd 0
scoreboard players set #thrown kd 0
scoreboard players set #loose kd 0
scoreboard players set #wound kd 0
scoreboard players set #off kd 0
scoreboard players set #far kd 0
scoreboard players set #hp kd 3200
bossbar add mounted-knight-demo:knight "The Mounted Knight"
bossbar set mounted-knight-demo:knight max 3200
bossbar set mounted-knight-demo:knight value 3200
bossbar set mounted-knight-demo:knight color red
bossbar set mounted-knight-demo:knight visible false
function {{own:knight/place}}
schedule function {{own:knight/tick}} 1t
