# It has fallen: what walked goes over on its back, and is water.
function {{own:night/guest/hull_gone}}
execute as @e[type=minecraft:block_display,tag=ht_guest,limit=250] at @s rotated ~ -78 positioned ~ ~1.6 ~ run tp @s ~ ~ ~ ~ ~
execute as @e[type=minecraft:block_display,tag=ht_guest,limit=1] at @s run function {{own:night/guest/breaks}}
schedule function {{own:night/guest/runs_off}} 16t
