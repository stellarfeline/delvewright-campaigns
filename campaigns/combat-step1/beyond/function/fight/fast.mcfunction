scoreboard players set #v cs 0
execute if predicate combat-step1:fight/fast/8 run scoreboard players set #v cs 8
execute if predicate combat-step1:fight/fast/16 run scoreboard players set #v cs 16
execute if predicate combat-step1:fight/fast/24 run scoreboard players set #v cs 24
execute if predicate combat-step1:fight/fast/32 run scoreboard players set #v cs 32
execute if predicate combat-step1:fight/fast/40 run scoreboard players set #v cs 40
execute if predicate combat-step1:fight/fast/48 run scoreboard players set #v cs 48
execute if predicate combat-step1:fight/fast/56 run scoreboard players set #v cs 56
execute if score #v cs matches 0 run return run function combat-step1:fight/fast_0
execute if score #v cs matches 8 run return run function combat-step1:fight/fast_1
execute if score #v cs matches 16 run return run function combat-step1:fight/fast_2
execute if score #v cs matches 24 run return run function combat-step1:fight/fast_3
execute if score #v cs matches 32 run return run function combat-step1:fight/fast_4
execute if score #v cs matches 40 run return run function combat-step1:fight/fast_5
execute if score #v cs matches 48 run return run function combat-step1:fight/fast_6
execute if score #v cs matches 56 run return run function combat-step1:fight/fast_7
