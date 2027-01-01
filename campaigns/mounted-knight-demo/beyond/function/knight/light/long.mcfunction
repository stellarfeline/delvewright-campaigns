execute store result score #r kd run random value 1..100
execute if score #r kd matches ..30 run return run scoreboard players set #more kd 0
execute if score #r kd matches ..72 run return run scoreboard players set #more kd 1
execute if score #r kd matches ..100 run return run scoreboard players set #more kd 2
