tag @s add cs_me
execute if score @s cs_landed matches 0 at @s positioned ~ ~1.25 ~ as @e[tag=cs_target,distance=..5.4] run function combat-step2:fight/shape/big
tag @s remove cs_me
