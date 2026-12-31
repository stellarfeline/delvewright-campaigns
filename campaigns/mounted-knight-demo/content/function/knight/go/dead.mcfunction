scoreboard players set #state kd 16
scoreboard players set #t kd 0
tag @a remove kd_hit
bossbar set mounted-knight-demo:knight value 0
tellraw @a {"text":"The knight is down. Rest at the fire and he rides again.","color":"gold"}
