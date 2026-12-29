# As the wave: on over the ground, a step up or down with it.
tp @s ^ ^ ^1.1
execute at @s if block ~ ~0.2 ~ #minecraft:replaceable if block ~ ~-0.8 ~ #minecraft:replaceable run tp @s ~ ~-1 ~
execute at @s unless block ~ ~0.2 ~ #minecraft:replaceable unless block ~ ~1.2 ~ #minecraft:replaceable run return run function {{own:night/guest/breaks_up}}
execute at @s unless block ~ ~0.2 ~ #minecraft:replaceable run tp @s ~ ~1 ~
execute at @s positioned ~ ~1 ~ as @a[distance=..1.9,gamemode=adventure] run scoreboard players set @s ht_bitten 2
execute at @s positioned ^-1.4 ^0.3 ^ run particle minecraft:splash ~ ~ ~ 0.3 0.5 0.3 0.05 22 force
execute at @s positioned ^-1.4 ^0.3 ^ run particle minecraft:cloud ~ ~ ~ 0.3 0.3 0.3 0.05 2 force
execute at @s positioned ^-0.5 ^0.3 ^ run particle minecraft:splash ~ ~ ~ 0.3 0.5 0.3 0.05 22 force
execute at @s positioned ^-0.5 ^0.3 ^ run particle minecraft:cloud ~ ~ ~ 0.3 0.3 0.3 0.05 2 force
execute at @s positioned ^0.5 ^0.3 ^ run particle minecraft:splash ~ ~ ~ 0.3 0.5 0.3 0.05 22 force
execute at @s positioned ^0.5 ^0.3 ^ run particle minecraft:cloud ~ ~ ~ 0.3 0.3 0.3 0.05 2 force
execute at @s positioned ^1.4 ^0.3 ^ run particle minecraft:splash ~ ~ ~ 0.3 0.5 0.3 0.05 22 force
execute at @s positioned ^1.4 ^0.3 ^ run particle minecraft:cloud ~ ~ ~ 0.3 0.3 0.3 0.05 2 force
execute at @s run playsound minecraft:entity.player.splash hostile @a ~ ~ ~ 0.7 0.6
