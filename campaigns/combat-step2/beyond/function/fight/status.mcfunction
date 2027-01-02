scoreboard players set @s cs_say 30
execute positioned {{pos:anchor/node-camp}} unless entity @s[distance=..14] run return 0
execute if score @s cs_mode matches 0 run title @s actionbar "重剑士  the weighty fighter"
execute if score @s cs_mode matches 1 run title @s actionbar "原版的剑  the game's own sword"
