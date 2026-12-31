scoreboard players set #thrown kd 1
scoreboard players add #thrown_ever kd 1
scoreboard players set #loose kd 1
kill @e[tag=kd_barrel,type=!minecraft:player]
kill @e[tag=kd_neck,type=!minecraft:player]
kill @e[tag=kd_rump,type=!minecraft:player]
function {{own:knight/go/thrown}}
