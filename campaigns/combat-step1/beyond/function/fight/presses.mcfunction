execute as @e[type=minecraft:interaction,tag=cs_blow_0] if data entity @s interaction on target run function combat-step1:fight/choose/blow_0
execute as @e[type=minecraft:interaction,tag=cs_blow_0] if data entity @s attack on attacker run function combat-step1:fight/choose/blow_0
execute as @e[type=minecraft:interaction,tag=cs_blow_1] if data entity @s interaction on target run function combat-step1:fight/choose/blow_1
execute as @e[type=minecraft:interaction,tag=cs_blow_1] if data entity @s attack on attacker run function combat-step1:fight/choose/blow_1
execute as @e[type=minecraft:interaction,tag=cs_blow_2] if data entity @s interaction on target run function combat-step1:fight/choose/blow_2
execute as @e[type=minecraft:interaction,tag=cs_blow_2] if data entity @s attack on attacker run function combat-step1:fight/choose/blow_2
execute as @e[type=minecraft:interaction,tag=cs_weight_0] if data entity @s interaction on target run function combat-step1:fight/choose/weight_0
execute as @e[type=minecraft:interaction,tag=cs_weight_0] if data entity @s attack on attacker run function combat-step1:fight/choose/weight_0
execute as @e[type=minecraft:interaction,tag=cs_weight_1] if data entity @s interaction on target run function combat-step1:fight/choose/weight_1
execute as @e[type=minecraft:interaction,tag=cs_weight_1] if data entity @s attack on attacker run function combat-step1:fight/choose/weight_1
execute as @e[type=minecraft:interaction,tag=cs_key_0] if data entity @s interaction on target run function combat-step1:fight/choose/key_0
execute as @e[type=minecraft:interaction,tag=cs_key_0] if data entity @s attack on attacker run function combat-step1:fight/choose/key_0
execute as @e[type=minecraft:interaction,tag=cs_key_1] if data entity @s interaction on target run function combat-step1:fight/choose/key_1
execute as @e[type=minecraft:interaction,tag=cs_key_1] if data entity @s attack on attacker run function combat-step1:fight/choose/key_1
execute as @e[type=minecraft:interaction,tag=cs_key_2] if data entity @s interaction on target run function combat-step1:fight/choose/key_2
execute as @e[type=minecraft:interaction,tag=cs_key_2] if data entity @s attack on attacker run function combat-step1:fight/choose/key_2
execute as @e[type=minecraft:interaction,tag=cs_style_0] if data entity @s interaction on target run function combat-step1:fight/choose/style_0
execute as @e[type=minecraft:interaction,tag=cs_style_0] if data entity @s attack on attacker run function combat-step1:fight/choose/style_0
execute as @e[type=minecraft:interaction,tag=cs_style_1] if data entity @s interaction on target run function combat-step1:fight/choose/style_1
execute as @e[type=minecraft:interaction,tag=cs_style_1] if data entity @s attack on attacker run function combat-step1:fight/choose/style_1
execute as @e[type=minecraft:interaction,tag=cs_style_2] if data entity @s interaction on target run function combat-step1:fight/choose/style_2
execute as @e[type=minecraft:interaction,tag=cs_style_2] if data entity @s attack on attacker run function combat-step1:fight/choose/style_2
execute as @e[type=minecraft:interaction,tag=cs_far_0] if data entity @s interaction on target run function combat-step1:fight/choose/far_0
execute as @e[type=minecraft:interaction,tag=cs_far_0] if data entity @s attack on attacker run function combat-step1:fight/choose/far_0
execute as @e[type=minecraft:interaction,tag=cs_far_1] if data entity @s interaction on target run function combat-step1:fight/choose/far_1
execute as @e[type=minecraft:interaction,tag=cs_far_1] if data entity @s attack on attacker run function combat-step1:fight/choose/far_1
execute as @e[type=minecraft:interaction,tag=cs_choice] run data remove entity @s interaction
execute as @e[type=minecraft:interaction,tag=cs_choice] run data remove entity @s attack
