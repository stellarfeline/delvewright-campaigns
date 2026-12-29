execute as @a[distance=..0.65,gamemode=adventure] if predicate hometide:stands run scoreboard players set @s ht_bitten 2
particle minecraft:splash ~ ~0.2 ~ 0.2 0.1 0.2 0.05 5 force
particle minecraft:dust{color:[0.75,0.95,0.95],scale:1.6} ~ ~0.25 ~ 0.1 0.15 0.1 0 1 force
