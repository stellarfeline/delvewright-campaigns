scoreboard players remove #ghosts kd 1
execute if score #ghosts kd matches 0 run execute positioned {{pos:anchor/node-field}} run tp @e[tag=kd_ghost,type=!minecraft:player] ~ ~-30 ~
