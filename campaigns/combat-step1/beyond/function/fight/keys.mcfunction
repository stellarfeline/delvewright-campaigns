scoreboard players operation @s cs_dir_was = @s cs_dir
scoreboard players set @s cs_dir 0
execute if predicate combat-step1:fight/forward run scoreboard players add @s cs_dir 1
execute if predicate combat-step1:fight/backward run scoreboard players add @s cs_dir 2
execute if predicate combat-step1:fight/left run scoreboard players add @s cs_dir 4
execute if predicate combat-step1:fight/right run scoreboard players add @s cs_dir 8
execute if score @s cs_dir matches 3 run scoreboard players set @s cs_dir 0
execute if score @s cs_dir matches 7 run scoreboard players set @s cs_dir 4
execute if score @s cs_dir matches 11 run scoreboard players set @s cs_dir 8
execute if score @s cs_dir matches 12 run scoreboard players set @s cs_dir 0
execute if score @s cs_dir matches 13 run scoreboard players set @s cs_dir 1
execute if score @s cs_dir matches 14 run scoreboard players set @s cs_dir 2
execute if score @s cs_dir matches 15 run scoreboard players set @s cs_dir 0
scoreboard players set #down cs 0
execute if score @s cs_key matches 0 if predicate combat-step1:fight/jump run scoreboard players set #down cs 1
execute if score @s cs_key matches 1 if score @s cs_dir matches 1.. if predicate combat-step1:fight/sneak run scoreboard players set #down cs 1
execute if score #down cs matches 1 if score @s cs_down matches 0 run function combat-step1:fight/wish
scoreboard players operation @s cs_down = #down cs
scoreboard players add @s cs_tap_t 1
execute if score @s cs_key matches 2 if score @s cs_dir matches 1.. if score @s cs_dir_was matches 0 run function combat-step1:fight/tap
