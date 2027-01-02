scoreboard players set @s cs_dir 0
scoreboard players operation #runkey_was cs = @s cs_runkey
execute store result score #rf cs if predicate combat-step2:fight/forward
execute if score #rf cs matches 1 run scoreboard players add @s cs_dir 1
execute store result score #rb cs if predicate combat-step2:fight/backward
execute if score #rb cs matches 1 run scoreboard players add @s cs_dir 2
execute store result score #rl cs if predicate combat-step2:fight/left
execute if score #rl cs matches 1 run scoreboard players add @s cs_dir 4
execute store result score #rr cs if predicate combat-step2:fight/right
execute if score #rr cs matches 1 run scoreboard players add @s cs_dir 8
scoreboard players operation #keys cs = @s cs_dir
execute if score @s cs_dir matches 3 run scoreboard players set @s cs_dir 0
execute if score @s cs_dir matches 7 run scoreboard players set @s cs_dir 4
execute if score @s cs_dir matches 11 run scoreboard players set @s cs_dir 8
execute if score @s cs_dir matches 12 run scoreboard players set @s cs_dir 0
execute if score @s cs_dir matches 13 run scoreboard players set @s cs_dir 1
execute if score @s cs_dir matches 14 run scoreboard players set @s cs_dir 2
execute if score @s cs_dir matches 15 run scoreboard players set @s cs_dir 0
scoreboard players add @s cs_rf_t 1
scoreboard players add @s cs_rb_t 1
scoreboard players add @s cs_rl_t 1
scoreboard players add @s cs_rr_t 1
scoreboard players add @s cs_any_t 1
scoreboard players add @s cs_sneak_t 1
execute if score @s cs_quiet matches 1.. run scoreboard players remove @s cs_quiet 1
execute if score @s cs_turned matches 1.. run scoreboard players remove @s cs_turned 1
execute store result score #jump cs if predicate combat-step2:fight/jump
execute store result score #sneak cs if predicate combat-step2:fight/sneak
execute store result score #run cs if predicate combat-step2:fight/running
execute store result score #runkey cs if predicate combat-step2:fight/sprint
scoreboard players set #tapped cs 0
execute if score @s cs_key matches 0 if score #jump cs matches 1 if score @s cs_jump_was matches 0 run function combat-step2:fight/wish
execute if score @s cs_key matches 1 run function combat-step2:fight/sneaks
execute if score @s cs_key matches 3 run function combat-step2:fight/sneaks
execute if score @s cs_key matches 2.. run function combat-step2:fight/taps
execute if score @s cs_key matches 2.. run function combat-step2:fight/unasked_run
scoreboard players operation @s cs_rf = #rf cs
scoreboard players operation @s cs_rb = #rb cs
scoreboard players operation @s cs_rl = #rl cs
scoreboard players operation @s cs_rr = #rr cs
scoreboard players operation @s cs_keys_was = #keys cs
scoreboard players operation @s cs_down = #sneak cs
scoreboard players operation @s cs_jump_was = #jump cs
scoreboard players operation @s cs_run = #run cs
scoreboard players operation @s cs_runkey = #runkey cs
