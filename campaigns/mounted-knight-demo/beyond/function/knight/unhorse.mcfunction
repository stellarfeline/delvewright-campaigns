scoreboard players set #thrown kd 1
scoreboard players add #thrown_ever kd 1
scoreboard players set #loose kd 1
attribute @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] minecraft:scale base set 1.3
attribute @e[type=minecraft:horse,tag=kd_rearer,limit=1,sort=arbitrary] minecraft:scale base set 0.0625
function {{own:knight/ghost/gone}}
execute positioned {{pos:anchor/node-field}} run tp @e[tag=kd_rearer,type=!minecraft:player] ~ ~-30 ~
execute positioned {{pos:anchor/node-field}} run tp @e[tag=kd_barrel,type=!minecraft:player] ~ ~-30 ~
execute positioned {{pos:anchor/node-field}} run tp @e[tag=kd_neck,type=!minecraft:player] ~ ~-30 ~
execute positioned {{pos:anchor/node-field}} run tp @e[tag=kd_rump,type=!minecraft:player] ~ ~-30 ~
function {{own:knight/go/thrown}}
