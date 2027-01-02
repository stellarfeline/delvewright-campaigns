scoreboard players set #open kd 0
scoreboard players set #bal kd 0
scoreboard players set #sure kd 130
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Glowing set value 0b
data modify entity @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] Glowing set value 0b
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] Glowing set value 0b
bossbar set combat-step2:knight color red
bossbar set combat-step2:knight name "马上骑士  The Mounted Knight"
bossbar set combat-step2:balance value 0
