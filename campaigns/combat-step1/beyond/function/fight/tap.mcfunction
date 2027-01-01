execute if score @s cs_tap_t matches ..6 if score @s cs_tap_d = @s cs_dir run function combat-step1:fight/wish
scoreboard players operation @s cs_tap_d = @s cs_dir
scoreboard players set @s cs_tap_t 0
