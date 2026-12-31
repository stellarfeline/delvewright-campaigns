scoreboard objectives add kd dummy
scoreboard objectives add kd_wound dummy
scoreboard objectives add kd_high dummy
scoreboard objectives add kd_guard dummy
scoreboard objectives add kd_slot dummy
scoreboard objectives add kd_ask dummy
scoreboard players set #3600 kd 3600
scoreboard players add #fresh kd 1
execute unless score #lawn kd matches 1 run function {{own:knight/lawn}}
execute store result score #n kd if entity @e[tag=kd,type=!minecraft:player]
execute unless score #n kd matches 14 run function {{own:knight/make}}
attribute @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] minecraft:scale base set 1.3
attribute @e[type=minecraft:horse,tag=kd_rearer,limit=1,sort=arbitrary] minecraft:scale base set 0.0625
execute positioned {{pos:anchor/node-camp}} run tp @e[type=minecraft:marker,tag=kd_beat,limit=1,sort=arbitrary] ~ ~ ~36 0 0
execute at @e[type=minecraft:marker,tag=kd_beat,limit=1,sort=arbitrary] run tp @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] ~13 ~ ~ 0 0
tp @e[type=minecraft:marker,tag=kd_seen1,limit=1,sort=arbitrary] @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary]
tp @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary]
tag @a remove kd_hit
tag @a remove kd_prey
tag @a remove kd_live
scoreboard players set @a kd_wound 0
scoreboard players set #state kd 0
scoreboard players set #t kd 0
scoreboard players set #blows kd 0
scoreboard players set #again kd 0
scoreboard players set #leapt kd 0
scoreboard players set #lost kd 0
scoreboard players set #fell kd 0
scoreboard players set #thrown kd 0
scoreboard players set #loose kd 0
scoreboard players set #wound kd 0
scoreboard players set #off kd 0
scoreboard players set #far kd 0
scoreboard players set #hp kd 1600
bossbar add mounted-knight-demo:knight "The Mounted Knight"
bossbar set mounted-knight-demo:knight max 1600
bossbar set mounted-knight-demo:knight value 1600
bossbar set mounted-knight-demo:knight color red
bossbar set mounted-knight-demo:knight visible false
function {{own:knight/place}}
schedule function {{own:knight/tick}} 1t
