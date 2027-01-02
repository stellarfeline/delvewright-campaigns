execute as @e[tag=kd_flesh,type=!minecraft:player] store result score @s kd run data get entity @s Health 10
scoreboard players set #least kd 10240
scoreboard players operation #least kd < @e[tag=kd_flesh,type=!minecraft:player] kd
scoreboard players set #wound kd 10240
scoreboard players operation #wound kd -= #least kd
scoreboard players operation #tipped kd = #wound kd
scoreboard players set #c kd 160
scoreboard players operation #tipped kd *= #c kd
scoreboard players operation #tipped kd /= #1000 kd
scoreboard players operation #tip kd += #tipped kd
scoreboard players operation #wound kd += #struck kd
scoreboard players set #struck kd 0
execute if score #open kd matches 1 run function {{own:knight/open_wound}}
execute if score #wound kd matches 1.. run function {{own:knight/wounded}}
execute if score #tip kd matches 1.. run function {{own:knight/balance/tipped}}
scoreboard players remove #sure kd 1
scoreboard players add #bal_t kd 1
execute if score #bal kd matches 1.. if score #bal_t kd matches 120.. run scoreboard players remove #bal kd 1
execute if score #open kd matches 0 store result bossbar combat-step2:balance value run scoreboard players get #bal kd
