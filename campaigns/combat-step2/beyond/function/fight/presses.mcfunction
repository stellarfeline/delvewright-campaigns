execute as @e[type=minecraft:interaction,tag=cs_mode_0] if data entity @s interaction on target run function combat-step2:fight/choose/mode_0
execute as @e[type=minecraft:interaction,tag=cs_mode_0] if data entity @s attack on attacker run function combat-step2:fight/choose/mode_0
execute as @e[type=minecraft:interaction,tag=cs_mode_1] if data entity @s interaction on target run function combat-step2:fight/choose/mode_1
execute as @e[type=minecraft:interaction,tag=cs_mode_1] if data entity @s attack on attacker run function combat-step2:fight/choose/mode_1
execute as @e[type=minecraft:interaction,tag=cs_choice] run data remove entity @s interaction
execute as @e[type=minecraft:interaction,tag=cs_choice] run data remove entity @s attack
