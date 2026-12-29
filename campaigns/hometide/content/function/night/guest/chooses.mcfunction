# As the body: who is where, and what for them.
scoreboard players set in-1 ht_night 0
scoreboard players set in-2 ht_night 0
execute rotated ~ 0 positioned ^0 ^1 ^1.5 if entity @a[distance=..2.6,gamemode=adventure] run scoreboard players set in-1 ht_night 1
execute rotated ~ 0 positioned ^-2.6 ^1 ^2.2 if entity @a[distance=..2.4,gamemode=adventure] run scoreboard players set in-1 ht_night 1
execute rotated ~ 0 positioned ^2.6 ^1 ^2.2 if entity @a[distance=..2.4,gamemode=adventure] run scoreboard players set in-1 ht_night 1
execute rotated ~ 0 positioned ^-1.3 ^1 ^4 if entity @a[distance=..2.2,gamemode=adventure] run scoreboard players set in-1 ht_night 1
execute rotated ~ 0 positioned ^1.3 ^1 ^4 if entity @a[distance=..2.2,gamemode=adventure] run scoreboard players set in-1 ht_night 1
execute rotated ~ 0 positioned ^-4.4 ^1 ^-1 if entity @a[distance=..3,gamemode=adventure] run scoreboard players set in-2 ht_night 1
execute rotated ~ 0 positioned ^4.4 ^1 ^-1 if entity @a[distance=..3,gamemode=adventure] run scoreboard players set in-2 ht_night 1
execute rotated ~ 0 positioned ^-4.2 ^1 ^-5.5 if entity @a[distance=..3.3,gamemode=adventure] run scoreboard players set in-2 ht_night 1
execute rotated ~ 0 positioned ^4.2 ^1 ^-5.5 if entity @a[distance=..3.3,gamemode=adventure] run scoreboard players set in-2 ht_night 1
execute rotated ~ 0 positioned ^0 ^1 ^-9 if entity @a[distance=..3.3,gamemode=adventure] run scoreboard players set in-2 ht_night 1
execute if score turns ht_night matches 3.. if entity @a[distance=..9,gamemode=adventure] run return run function {{own:night/guest/means_3}}
execute if score in-2 ht_night matches 1 if score in-1 ht_night matches 0 run return run function {{own:night/guest/means_2}}
execute if score in-2 ht_night matches 1 if score last ht_night matches 1 run return run function {{own:night/guest/means_2}}
execute if score in-1 ht_night matches 1 run return run function {{own:night/guest/means_1}}
execute if score sea ht_night matches 100.. if entity @a[distance=8..26,gamemode=adventure] run return run function {{own:night/guest/means_4}}
