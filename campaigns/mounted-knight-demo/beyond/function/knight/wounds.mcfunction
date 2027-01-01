execute as @e[tag=kd_flesh,type=!minecraft:player] store result score @s kd run data get entity @s Health 10
scoreboard players set #least kd 10240
scoreboard players operation #least kd < @e[tag=kd_flesh,type=!minecraft:player] kd
scoreboard players set #wound kd 10240
scoreboard players operation #wound kd -= #least kd
execute if score #wound kd matches 1.. run function {{own:knight/wounded}}
