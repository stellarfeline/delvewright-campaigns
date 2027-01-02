scoreboard players set #bal kd 0
scoreboard players set #open kd 1
scoreboard players add #breaks kd 1
attribute @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] minecraft:scale base set 1.3
attribute @e[type=minecraft:horse,tag=kd_rearer,limit=1,sort=arbitrary] minecraft:scale base set 0.0625
data modify entity @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] EatingHaystack set value 0b
execute if score #state kd matches 3..5 run function {{own:knight/ghost/gone}}
team add kd_open
team modify kd_open color gold
team join kd_open @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary]
team join kd_open @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary]
team join kd_open @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary]
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Glowing set value 1b
data modify entity @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] Glowing set value 1b
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] Glowing set value 1b
bossbar set combat-step2:knight color yellow
bossbar set combat-step2:knight name "失衡  OFF BALANCE"
bossbar set combat-step2:balance value 100
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:item.shield.break hostile @a ~ ~1 ~ 2 0.5
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:block.bell.use hostile @a ~ ~1 ~ 2 0.6
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:block.anvil.land hostile @a ~ ~1 ~ 1 0.7
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run playsound minecraft:entity.iron_golem.damage hostile @a ~ ~1 ~ 2 0.6
execute at @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] positioned ~ ~1.69 ~ run particle minecraft:explosion ~ ~ ~ 0 0 0 0 1 force
execute at @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] positioned ~ ~1.69 ~ run particle minecraft:wax_on ~ ~ ~ 0.5 0.6 0.5 8 50 force
title @a[tag=kd_live] times 0 12 8
title @a[tag=kd_live] subtitle {"text":"失衡  OFF BALANCE","color":"gold","bold":true}
title @a[tag=kd_live] title ""
execute if score #thrown kd matches 1 run return run function {{own:knight/go/foot_reel}}
function {{own:knight/go/reel}}
