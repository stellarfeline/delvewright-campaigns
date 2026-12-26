data remove entity @e[type=minecraft:interaction,tag=mcs_click,limit=1] interaction
data remove entity @e[type=minecraft:interaction,tag=mcs_click,limit=1] attack
execute if score rest mcs matches ..0 run scoreboard players add clicks mcs 1
execute if score rest mcs matches ..0 run scoreboard players set rest mcs 30
