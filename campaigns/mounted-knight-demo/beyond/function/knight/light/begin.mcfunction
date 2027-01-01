scoreboard players set #links kd 0
scoreboard players set #ending kd 0
function {{own:knight/light/long}}
execute store result score #r kd run random value 1..100
execute if score #more kd matches 1.. if score #r kd matches ..22 run scoreboard players set #ending kd 1
