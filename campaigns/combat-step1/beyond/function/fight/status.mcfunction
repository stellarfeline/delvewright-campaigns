scoreboard players set @s cs_say 30
execute if score @s cs_blow matches 0 run data modify storage combat-step1:say blow set value "出手A 先举后落 raise first"
execute if score @s cs_blow matches 1 run data modify storage combat-step1:say blow set value "出手B 一点就落 on the click"
execute if score @s cs_blow matches 2 run data modify storage combat-step1:say blow set value "出手C 短举 short draw"
execute if score @s cs_weight matches 0 run data modify storage combat-step1:say weight set value "重 heavy"
execute if score @s cs_weight matches 1 run data modify storage combat-step1:say weight set value "轻 light"
execute if score @s cs_key matches 0 run data modify storage combat-step1:say key set value "跳跃键 jump key"
execute if score @s cs_key matches 1 run data modify storage combat-step1:say key set value "潜行+方向 sneak+direction"
execute if score @s cs_key matches 2 run data modify storage combat-step1:say key set value "双击方向 double tap"
execute if score @s cs_style matches 0 run data modify storage combat-step1:say style set value "甩出 thrown"
execute if score @s cs_style matches 1 run data modify storage combat-step1:say style set value "猛冲 burst"
execute if score @s cs_far matches 0 run data modify storage combat-step1:say far set value "不放宽 strict"
execute if score @s cs_far matches 1 run data modify storage combat-step1:say far set value "放宽 kinder"
title @s actionbar [{"storage":"combat-step1:say","nbt":"blow","color":"white"},{"text":"  |  ","color":"dark_gray"},{"storage":"combat-step1:say","nbt":"weight","color":"white"},{"text":"  |  ","color":"dark_gray"},{"storage":"combat-step1:say","nbt":"key","color":"white"},{"text":"  |  ","color":"dark_gray"},{"storage":"combat-step1:say","nbt":"style","color":"white"},{"text":"  |  ","color":"dark_gray"},{"storage":"combat-step1:say","nbt":"far","color":"white"}]
