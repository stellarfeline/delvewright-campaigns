scoreboard players set #wait kd 0
execute store result score #r kd run random value 1..100
execute if score #r kd matches ..22 run scoreboard players set #wait kd 6
