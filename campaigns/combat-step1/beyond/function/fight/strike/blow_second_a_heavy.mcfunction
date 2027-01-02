tag @s add cs_me
execute if score @s cs_landed matches 0 at @s positioned ~ ~1.05 ~ as @e[tag=cs_target,distance=..5] run function combat-step1:fight/shape/blow_second_a_heavy
tag @s remove cs_me
