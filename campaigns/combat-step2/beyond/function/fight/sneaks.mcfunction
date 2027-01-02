execute if score #sneak cs matches 1 if score @s cs_down matches 0 run function combat-step2:fight/sneak_begins
execute if score @s cs_sneak_used matches 1 run return 0
execute if score #sneak cs matches 0 if score @s cs_down matches 1 if score @s cs_dir matches 0 if score @s cs_sneak_t matches ..5 run return run function combat-step2:fight/wish
execute if score @s cs_dir matches 0 run return 0
execute if score #sneak cs matches 1 if score @s cs_sneak_t matches ..8 run return run function combat-step2:fight/wish
execute if score @s cs_sneak_t matches ..4 run function combat-step2:fight/wish
