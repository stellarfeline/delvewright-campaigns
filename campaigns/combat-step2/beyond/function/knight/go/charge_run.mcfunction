scoreboard players set #state kd 4
scoreboard players set #t kd 0
tag @a remove kd_hit
scoreboard players set #reared kd 0
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~1 ~ 1.6 1.2
