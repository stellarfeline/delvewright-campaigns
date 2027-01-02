execute as @e[type=minecraft:interaction,tag=kd_set_bare] if data entity @s interaction on target run function {{own:knight/wear/bare}}
execute as @e[type=minecraft:interaction,tag=kd_set_bare] if data entity @s attack on attacker run function {{own:knight/wear/bare}}
execute as @e[type=minecraft:interaction,tag=kd_set_iron] if data entity @s interaction on target run function {{own:knight/wear/iron}}
execute as @e[type=minecraft:interaction,tag=kd_set_iron] if data entity @s attack on attacker run function {{own:knight/wear/iron}}
execute as @e[type=minecraft:interaction,tag=kd_set_diamond] if data entity @s interaction on target run function {{own:knight/wear/diamond}}
execute as @e[type=minecraft:interaction,tag=kd_set_diamond] if data entity @s attack on attacker run function {{own:knight/wear/diamond}}
execute as @e[type=minecraft:interaction,tag=kd_set_netherite] if data entity @s interaction on target run function {{own:knight/wear/netherite}}
execute as @e[type=minecraft:interaction,tag=kd_set_netherite] if data entity @s attack on attacker run function {{own:knight/wear/netherite}}
execute as @e[type=minecraft:interaction,tag=kd_set] run data remove entity @s interaction
execute as @e[type=minecraft:interaction,tag=kd_set] run data remove entity @s attack
