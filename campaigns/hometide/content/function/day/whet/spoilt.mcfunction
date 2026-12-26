scoreboard players set on ht_day 0
execute positioned {{pos:anchor/forge-anvil}} run playsound minecraft:entity.item.break block @a ~ ~ ~ 1 0.8
execute positioned {{pos:anchor/forge-anvil}} run title @a[distance=..12] actionbar "Too long. Lay it on again."
