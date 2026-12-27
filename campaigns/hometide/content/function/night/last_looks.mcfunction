# As one of the last few. `ht_away`: for how long nobody of the party has been near it. `ht_called`: this player is the one it goes for.
scoreboard players add @s ht_away 1
execute if entity @a[distance=..16,gamemode=adventure] run scoreboard players set @s ht_away 0
execute unless score @s ht_away matches 16.. run return 0
scoreboard players set @s ht_away 0
scoreboard players set @p[gamemode=adventure] ht_called 1
