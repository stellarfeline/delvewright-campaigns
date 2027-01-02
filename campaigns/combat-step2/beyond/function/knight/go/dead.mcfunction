scoreboard players set #state kd 28
scoreboard players set #t kd 0
tag @a remove kd_hit
scoreboard players set #reared kd 0
bossbar set combat-step2:knight value 0
tellraw @a {"text":"骑士倒下了。在火边休息，他会再来。  The knight is down. Rest at the fire and he rides again.","color":"gold"}
