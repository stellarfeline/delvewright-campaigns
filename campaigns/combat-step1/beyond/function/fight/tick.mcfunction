schedule function combat-step1:fight/tick 1t
execute unless entity @a run return 0
scoreboard players add #tick cs 1
scoreboard players operation #second cs = #tick cs
scoreboard players set #n cs 20
scoreboard players operation #second cs %= #n cs
execute if score #second cs matches 0 run function combat-step1:fight/seconds
tag @a remove cs_live
tag @e[type=minecraft:player,gamemode=adventure] add cs_live
function combat-step1:fight/post
function combat-step1:fight/dummy
function combat-step1:fight/numbers
execute as @a[gamemode=adventure] at @s run function combat-step1:fight/turn
function combat-step1:fight/presses
function combat-step1:fight/arcs
