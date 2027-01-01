execute store result score #r kd run random value 1..100
execute if score #r kd matches ..24 run return run scoreboard players set #more kd 0
execute if score #r kd matches ..68 run return run scoreboard players set #more kd 1
execute if score #r kd matches ..100 run return run scoreboard players set #more kd 2
