# What the player holds, laid on her bench: a picture of it. The thing itself never leaves the hand.
scoreboard players set kelda-bench ht_day 1
kill @e[type=minecraft:item_display,tag=ht_given]
execute positioned {{pos:anchor/cat-bench}} run summon minecraft:item_display ~ ~ ~ {Tags:["ht_given"],teleport_duration:3,brightness:{sky:15,block:8},transformation:{left_rotation:[0.7071f,0f,0f,0.7071f],right_rotation:[0f,0f,0f,1f],translation:[0f,0f,0f],scale:[0.62f,0.62f,0.62f]}}
execute positioned {{pos:anchor/cat-bench}} run tp @e[type=minecraft:item_display,tag=ht_given,limit=1] ~0.5 ~0.56 ~0.5
item replace entity @e[type=minecraft:item_display,tag=ht_given,limit=1] contents with minecraft:bowl
execute if items entity @s weapon.mainhand * run item replace entity @e[type=minecraft:item_display,tag=ht_given,limit=1] contents from entity @s weapon.mainhand
