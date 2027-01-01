execute unless entity @e[type=minecraft:interaction,tag=cs_choice,distance=..6] run return 0
tag @s add cs_me
execute if score #pressed cs matches 0 anchored eyes positioned ^ ^ ^0.4 as @e[type=minecraft:interaction,tag=cs_choice,distance=..2.2] positioned ~-0.5 ~-0.5 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run function combat-step1:fight/pointed
execute if score #pressed cs matches 0 anchored eyes positioned ^ ^ ^0.8 as @e[type=minecraft:interaction,tag=cs_choice,distance=..2.2] positioned ~-0.5 ~-0.5 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run function combat-step1:fight/pointed
execute if score #pressed cs matches 0 anchored eyes positioned ^ ^ ^1.2 as @e[type=minecraft:interaction,tag=cs_choice,distance=..2.2] positioned ~-0.5 ~-0.5 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run function combat-step1:fight/pointed
execute if score #pressed cs matches 0 anchored eyes positioned ^ ^ ^1.6 as @e[type=minecraft:interaction,tag=cs_choice,distance=..2.2] positioned ~-0.5 ~-0.5 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run function combat-step1:fight/pointed
execute if score #pressed cs matches 0 anchored eyes positioned ^ ^ ^2 as @e[type=minecraft:interaction,tag=cs_choice,distance=..2.2] positioned ~-0.5 ~-0.5 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run function combat-step1:fight/pointed
execute if score #pressed cs matches 0 anchored eyes positioned ^ ^ ^2.4 as @e[type=minecraft:interaction,tag=cs_choice,distance=..2.2] positioned ~-0.5 ~-0.5 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run function combat-step1:fight/pointed
execute if score #pressed cs matches 0 anchored eyes positioned ^ ^ ^2.8 as @e[type=minecraft:interaction,tag=cs_choice,distance=..2.2] positioned ~-0.5 ~-0.5 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run function combat-step1:fight/pointed
execute if score #pressed cs matches 0 anchored eyes positioned ^ ^ ^3.2 as @e[type=minecraft:interaction,tag=cs_choice,distance=..2.2] positioned ~-0.5 ~-0.5 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run function combat-step1:fight/pointed
execute if score #pressed cs matches 0 anchored eyes positioned ^ ^ ^3.6 as @e[type=minecraft:interaction,tag=cs_choice,distance=..2.2] positioned ~-0.5 ~-0.5 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run function combat-step1:fight/pointed
execute if score #pressed cs matches 0 anchored eyes positioned ^ ^ ^4 as @e[type=minecraft:interaction,tag=cs_choice,distance=..2.2] positioned ~-0.5 ~-0.5 ~-0.5 if entity @s[dx=0,dy=0,dz=0] run function combat-step1:fight/pointed
tag @s remove cs_me
