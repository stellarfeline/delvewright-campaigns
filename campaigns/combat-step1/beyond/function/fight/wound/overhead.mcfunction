scoreboard players add @s cs_wounds 1
scoreboard players set @s cs_pend 0
scoreboard players operation #cut cs = @s cs_wind
execute at @e[type=minecraft:marker,tag=cs_post,limit=1] run damage @s 10 combat-step1:beam at ~ ~ ~
execute at @s run playsound minecraft:entity.player.attack.crit player @a ~ ~1 ~ 1 0.7
execute at @s run playsound minecraft:block.wood.break player @a ~ ~1 ~ 1.4 0.6
execute at @s run particle minecraft:crit ~ ~1 ~ 0.3 0.4 0.3 0.5 20
execute store result score #hp cs run data get entity @s Health 10
execute if score #hp cs matches ..0 run return 0
execute if score @s cs_steady matches ..0 run function combat-step1:fight/start/stagger_overhead
execute if score #cut cs matches 1 run function combat-step1:fight/cut_off
scoreboard players set #along cs 350
scoreboard players set #up cs 50
execute at @e[type=minecraft:marker,tag=cs_post,limit=1] facing entity @s feet rotated ~0 0 run function combat-step1:fight/throw
