# It runs out along the ground, and passes under whoever is in the air.
execute if score ring ht_night matches 1 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_0}}
execute if score ring ht_night matches 2 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_1}}
execute if score ring ht_night matches 3 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_2}}
execute if score ring ht_night matches 4 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_3}}
execute if score ring ht_night matches 5 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_4}}
execute if score ring ht_night matches 6 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_5}}
execute if score ring ht_night matches 7 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_6}}
execute if score ring ht_night matches 8 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_7}}
execute if score ring ht_night matches 9 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_8}}
execute if score ring ht_night matches 10 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_9}}
execute if score ring ht_night matches 11 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_10}}
execute if score ring ht_night matches 12 at @e[type=minecraft:marker,tag=ht_guest_ring,limit=1] run function {{own:night/guest/ring_11}}
scoreboard players add ring ht_night 1
execute if score ring ht_night matches 13.. run scoreboard players set ring ht_night 0
