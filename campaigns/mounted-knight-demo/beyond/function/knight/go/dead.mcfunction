scoreboard players set #state kd 18
scoreboard players set #t kd 0
tag @a remove kd_hit
scoreboard players set #early kd 0
bossbar set mounted-knight-demo:knight value 0
tellraw @a {"text":"The knight is down. Rest at the fire and he rides again.","color":"gold"}
