execute as @e[type=minecraft:block_display,tag=ht_guest_mouth,limit=100] run data modify entity @s transformation set from entity @s data.shut
execute as @e[type=minecraft:block_display,tag=ht_guest_mouth,limit=100] run data merge entity @s {start_interpolation:0,interpolation_duration:3}
