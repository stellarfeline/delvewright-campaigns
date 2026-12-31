scoreboard players set @a[tag=kd_live] kd_guard 0
scoreboard players add @a[tag=kd_live] kd_slot 0
execute as @a[tag=kd_live] run scoreboard players operation @s kd_ask = @s kd_slot
