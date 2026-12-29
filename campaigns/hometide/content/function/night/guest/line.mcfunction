# One step of the wave's way, marked.
tp @s ^ ^ ^1.1
execute at @s if block ~ ~0.2 ~ #minecraft:replaceable if block ~ ~-0.8 ~ #minecraft:replaceable run tp @s ~ ~-1 ~
execute at @s unless block ~ ~0.2 ~ #minecraft:replaceable unless block ~ ~1.2 ~ #minecraft:replaceable run return run scoreboard players set line ht_night 0
execute at @s unless block ~ ~0.2 ~ #minecraft:replaceable run tp @s ~ ~1 ~
execute at @s positioned ^-1.615 ^ ^0 run function {{own:night/guest/mark_at}}
execute at @s positioned ^-1.615 ^ ^0.55 run function {{own:night/guest/mark_at}}
execute at @s positioned ^1.615 ^ ^0 run function {{own:night/guest/mark_at}}
execute at @s positioned ^1.615 ^ ^0.55 run function {{own:night/guest/mark_at}}
