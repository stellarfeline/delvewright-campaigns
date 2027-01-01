execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] unless entity @a[tag=kd_prey,limit=1,distance=..16] run function {{own:knight/turn_0_6_0}}
execute as @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] at @s run tp @s ^ ^ ^0.85
function {{own:knight/loop/charge}}
function {{own:knight/ghost/ride}}
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] positioned ^3 ^ ^-2.2 as @a[tag=kd_live,tag=!kd_ghosted,distance=..9] run function {{own:knight/hurt/ghost}}
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] positioned ^-3 ^ ^-2.2 as @a[tag=kd_live,tag=!kd_ghosted,distance=..9] run function {{own:knight/hurt/ghost}}
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] positioned ^6 ^ ^-4.4 as @a[tag=kd_live,tag=!kd_ghosted,distance=..9] run function {{own:knight/hurt/ghost}}
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] positioned ^-6 ^ ^-4.4 as @a[tag=kd_live,tag=!kd_ghosted,distance=..9] run function {{own:knight/hurt/ghost}}
scoreboard players operation #c kd = #t kd
scoreboard players set #n kd 3
scoreboard players operation #c kd %= #n kd
execute if score #c kd matches 0 run execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.horse.gallop hostile @a ~ ~1 ~ 1.3 1.2
execute at @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] as @a[tag=kd_live,tag=!kd_hit,distance=..9] run function {{own:knight/hurt/charge}}
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run particle minecraft:block{block_state:"minecraft:grass_block"} ^ ^0.1 ^-1 0.4 0.05 0.4 0 6
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] positioned ^ ^ ^-60 if entity @e[type=minecraft:marker,tag=kd_mark,limit=1,sort=arbitrary,distance=..60] run return run function {{own:knight/run_past}}
execute if score #t kd matches 60 run function {{own:knight/run_past}}
