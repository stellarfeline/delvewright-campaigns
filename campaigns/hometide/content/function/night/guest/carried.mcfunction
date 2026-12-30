# What walks over the body, put where the last line says and turned as it says; and what of it is struck.
tp @e[type=minecraft:block_display,tag=ht_guest,limit=250] ~ ~ ~ ~ ~
execute positioned ^0 ^4.8 ^1 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_0,limit=1] ~ ~ ~
execute positioned ^0 ^1.8 ^-4.5 positioned ~ ~-1.08 ~ run tp @e[type=minecraft:bat,tag=ht_hull_1,limit=1] ~ ~ ~
execute positioned ^0 ^6.8 ^-2.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_2,limit=1] ~ ~ ~
execute positioned ^0 ^2.8 ^0 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_3,limit=1] ~ ~ ~
execute positioned ^0 ^5.3 ^-6 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_4,limit=1] ~ ~ ~
execute positioned ^0 ^1.8 ^-2.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_5,limit=1] ~ ~ ~
execute positioned ^2.5 ^3.8 ^-1 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_6,limit=1] ~ ~ ~
execute positioned ^-2.5 ^3.8 ^-1 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_7,limit=1] ~ ~ ~
execute positioned ^2.5 ^3.8 ^-4 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_8,limit=1] ~ ~ ~
execute positioned ^-2.5 ^3.8 ^-4 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_9,limit=1] ~ ~ ~
execute positioned ^1.5 ^6.3 ^-4 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_10,limit=1] ~ ~ ~
execute positioned ^-1.5 ^6.3 ^-4 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_11,limit=1] ~ ~ ~
execute positioned ^1.5 ^4.8 ^0.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_12,limit=1] ~ ~ ~
execute positioned ^-1.5 ^4.8 ^0.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_13,limit=1] ~ ~ ~
execute positioned ^2.5 ^5.3 ^-3.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_14,limit=1] ~ ~ ~
execute positioned ^-2.5 ^5.3 ^-3.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_15,limit=1] ~ ~ ~
execute positioned ^1 ^3.8 ^-5.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_16,limit=1] ~ ~ ~
execute positioned ^-1 ^3.8 ^-5.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_17,limit=1] ~ ~ ~
execute positioned ^2.5 ^3.8 ^-2.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_18,limit=1] ~ ~ ~
execute positioned ^-2.5 ^3.8 ^-2.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_19,limit=1] ~ ~ ~
execute positioned ^1.5 ^2.8 ^0.5 positioned ~ ~-1.08 ~ run tp @e[type=minecraft:bat,tag=ht_hull_20,limit=1] ~ ~ ~
execute positioned ^-1.5 ^2.8 ^0.5 positioned ~ ~-1.08 ~ run tp @e[type=minecraft:bat,tag=ht_hull_21,limit=1] ~ ~ ~
execute positioned ^2 ^7 ^1 positioned ~ ~-1.08 ~ run tp @e[type=minecraft:bat,tag=ht_hull_22,limit=1] ~ ~ ~
execute positioned ^-2 ^7 ^1 positioned ~ ~-1.08 ~ run tp @e[type=minecraft:bat,tag=ht_hull_23,limit=1] ~ ~ ~
execute positioned ^1.5 ^1.8 ^-2.5 positioned ~ ~-1.08 ~ run tp @e[type=minecraft:bat,tag=ht_hull_24,limit=1] ~ ~ ~
execute positioned ^-1.5 ^1.8 ^-2.5 positioned ~ ~-1.08 ~ run tp @e[type=minecraft:bat,tag=ht_hull_25,limit=1] ~ ~ ~
execute positioned ^2.5 ^5.3 ^-1.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_26,limit=1] ~ ~ ~
execute positioned ^-2.5 ^5.3 ^-1.5 positioned ~ ~-1.98 ~ run tp @e[type=minecraft:bat,tag=ht_hull_27,limit=1] ~ ~ ~
# Whoever has their head in it still reaches what is in front of them.
execute as @a[distance=..16,gamemode=adventure] at @s anchored eyes positioned ^ ^ ^ as @e[type=minecraft:bat,tag=ht_hull,dx=0,dy=0,dz=0,limit=56] positioned ~-1 ~-1 ~-1 if entity @s[dx=0,dy=0,dz=0] at @s run tp @s ~ ~40 ~
