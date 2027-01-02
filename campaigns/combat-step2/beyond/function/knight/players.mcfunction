scoreboard players add @a kd_thrown 0
scoreboard players add @a kd_stag 0
scoreboard players add @a kd_drink 0
scoreboard players add @a kd_tired 0
scoreboard players remove @a[scores={kd_thrown=1..}] kd_thrown 1
execute as @a[scores={kd_thrown=1}] run item replace entity @s saddle with minecraft:air
scoreboard players add @a[scores={kd_stag=..-1}] kd_stag 1
scoreboard players remove @a[scores={kd_stag=1..}] kd_stag 1
execute as @a[scores={kd_stag=0},tag=kd_stagger] run function {{own:knight/steady}}
tag @a remove kd_stagger
tag @a[scores={kd_stag=1..}] add kd_stagger
scoreboard players remove @a[scores={kd_drink=1..}] kd_drink 1
scoreboard players remove @a[scores={kd_tired=1..}] kd_tired 1
execute as @a[tag=!kd_met,gamemode=adventure] if items entity @s container.* minecraft:iron_sword run function {{own:knight/met}}
execute as @a run attribute @s minecraft:movement_speed base set 0.1
execute as @a run attribute @s minecraft:entity_interaction_range base set 3
scoreboard players add #tick cs 1
scoreboard players operation #second cs = #tick cs
scoreboard players set #n cs 20
scoreboard players operation #second cs %= #n cs
execute if score #second cs matches 0 run function combat-step2:fight/seconds
tag @a remove cs_live
tag @e[type=minecraft:player,gamemode=adventure] add cs_live
tag @e[tag=kd_flesh,type=!minecraft:player,tag=!cs_target] add cs_target
execute as @a[gamemode=adventure] at @s run function combat-step2:fight/each
function combat-step2:knight/camp_clicks
function combat-step2:fight/presses
function combat-step2:fight/arcs
