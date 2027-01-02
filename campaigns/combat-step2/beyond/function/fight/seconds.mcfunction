function combat-step2:fight/camp
function combat-step2:fight/sign
tag @e[type=minecraft:interaction,tag=kd_set] add cs_choice
effect give @a[gamemode=adventure] minecraft:saturation 1 0 true
clear @a[gamemode=adventure] minecraft:iron_sword[!minecraft:custom_data~{cs_sword:1b},!minecraft:custom_data~{cs_plain:1b}]
