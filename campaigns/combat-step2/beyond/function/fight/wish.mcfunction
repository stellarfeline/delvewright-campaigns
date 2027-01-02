execute if score @s cs_quiet matches 1.. run return 0
scoreboard players set @s cs_want 2
scoreboard players set @s cs_want_t 7
scoreboard players operation @s cs_want_d = @s cs_dir
execute if score @s cs_dir matches 0 run scoreboard players operation @s cs_want_d = #tapped cs
scoreboard players set @s cs_quiet 4
scoreboard players set @s cs_sneak_used 1
scoreboard players set @s cs_rf_t 99
scoreboard players set @s cs_rb_t 99
scoreboard players set @s cs_rl_t 99
scoreboard players set @s cs_rr_t 99
scoreboard players set @s cs_any_t 99
scoreboard players set @s cs_gap 0
