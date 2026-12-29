# Torvald gives them out: one each round the party, and round again. `ht_has`: 3 waits for one, 2 is being given one, 1 has one.
scoreboard objectives add ht_day dummy
scoreboard objectives add ht_has dummy
scoreboard players set on ht_day 0
scoreboard players set blades ht_day 0
scoreboard players set @a ht_has 3
scoreboard players set blade-1 ht_day 1
execute unless entity @a[gamemode=adventure,scores={ht_has=3}] run scoreboard players set @a ht_has 3
execute positioned {{pos:anchor/forge-anvil}} run execute as @a[gamemode=adventure,scores={ht_has=3},sort=nearest,limit=1] run function {{own:day/whet/for_1}}
scoreboard players set blade-2 ht_day 1
execute unless entity @a[gamemode=adventure,scores={ht_has=3}] run scoreboard players set @a ht_has 3
execute positioned {{pos:anchor/forge-anvil}} run execute as @a[gamemode=adventure,scores={ht_has=3},sort=nearest,limit=1] run function {{own:day/whet/for_2}}
scoreboard players set blade-3 ht_day 1
execute unless entity @a[gamemode=adventure,scores={ht_has=3}] run scoreboard players set @a ht_has 3
execute positioned {{pos:anchor/forge-anvil}} run execute as @a[gamemode=adventure,scores={ht_has=3},sort=nearest,limit=1] run function {{own:day/whet/for_3}}
scoreboard players set blade-4 ht_day 1
execute unless entity @a[gamemode=adventure,scores={ht_has=3}] run scoreboard players set @a ht_has 3
execute positioned {{pos:anchor/forge-anvil}} run execute as @a[gamemode=adventure,scores={ht_has=3},sort=nearest,limit=1] run function {{own:day/whet/for_4}}
schedule function {{own:day/whet/kept}} 40t
