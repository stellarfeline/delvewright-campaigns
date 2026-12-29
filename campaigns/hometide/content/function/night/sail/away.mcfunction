# Stowed in the boat, or not begun.
kill @e[type=minecraft:block_display,tag=ht_sail_part]
kill @e[type=minecraft:interaction,tag=ht_sail_box]
kill @e[type=minecraft:marker,tag=ht_sail_good]
kill @e[type=minecraft:marker,tag=ht_sail_last]
scoreboard players set state ht_sail 0
scoreboard players set boat ht_sail 0
scoreboard players set clock ht_sail 0
scoreboard players set says ht_sail 0
scoreboard players set bends ht_sail 0
