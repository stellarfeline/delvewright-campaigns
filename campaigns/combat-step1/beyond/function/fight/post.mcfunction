scoreboard players add #pt cs 1
execute if score #pk cs matches 0 run return run function combat-step1:fight/swing/sweep
execute if score #pk cs matches 1 run return run function combat-step1:fight/swing/sweep_late
execute if score #pk cs matches 2 run return run function combat-step1:fight/swing/overhead
execute if score #pk cs matches 3 run return run function combat-step1:fight/swing/overhead_late
execute if score #pt cs matches 26.. if score #still cs matches 0 at @e[type=minecraft:marker,tag=cs_post,limit=1] if entity @a[tag=cs_live,distance=..11,limit=1,sort=nearest] run function combat-step1:fight/swing_next
