scoreboard players remove @s cs_stam 16
execute if score @s cs_stam matches ..0 run scoreboard players set @s cs_stam 0
scoreboard players set @s cs_idle 0
execute if score #through kd matches 1 run scoreboard players set #stagger kd 20
execute if score #through kd matches 1 run title @s times 0 8 5
execute if score #through kd matches 1 run title @s subtitle {"text": "盾被打开了  guard broken", "color": "red"}
execute if score #through kd matches 1 run title @s title ""
