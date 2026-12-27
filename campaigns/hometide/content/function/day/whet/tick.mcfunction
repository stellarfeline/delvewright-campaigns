# A blade on the stone, one tick of it.
execute unless score on ht_day matches 1 run return 0
scoreboard players add heat ht_day 1
execute if score heat ht_day matches 1 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.grindstone.use block @a ~ ~ ~ 0.8 0.62
execute if score heat ht_day matches 9 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.grindstone.use block @a ~ ~ ~ 0.8 0.80
execute if score heat ht_day matches 17 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.grindstone.use block @a ~ ~ ~ 0.8 0.98
execute if score heat ht_day matches 25 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.grindstone.use block @a ~ ~ ~ 0.8 1.16
execute if score heat ht_day matches 33 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.grindstone.use block @a ~ ~ ~ 0.8 1.34
execute if score heat ht_day matches 41 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.grindstone.use block @a ~ ~ ~ 0.8 1.50
execute if score heat ht_day matches 49 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.grindstone.use block @a ~ ~ ~ 0.8 1.50
execute if score heat ht_day matches 57 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.grindstone.use block @a ~ ~ ~ 0.8 1.50
execute if score heat ht_day matches 65 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.grindstone.use block @a ~ ~ ~ 0.8 1.50
execute if score heat ht_day matches 73 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.grindstone.use block @a ~ ~ ~ 0.8 1.50
execute positioned {{pos:anchor/forge-anvil}} run particle minecraft:crit ~ ~1.1 ~ 0.15 0.1 0.15 0.3 3
execute if score heat ht_day matches 40 positioned {{pos:anchor/forge-anvil}} run title @a[distance=..12] actionbar "Now!"
execute if score heat ht_day matches 40.. positioned {{pos:anchor/forge-anvil}} run particle minecraft:electric_spark ~ ~1.1 ~ 0.2 0.2 0.2 0.4 6
execute if score heat ht_day matches 40 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.amethyst_block.chime block @a ~ ~ ~ 1.6 1.8
execute if score heat ht_day matches 46 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.amethyst_block.chime block @a ~ ~ ~ 1.6 1.8
execute if score heat ht_day matches 52 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.amethyst_block.chime block @a ~ ~ ~ 1.6 1.8
execute if score heat ht_day matches 58 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.amethyst_block.chime block @a ~ ~ ~ 1.6 1.8
execute if score heat ht_day matches 64 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.amethyst_block.chime block @a ~ ~ ~ 1.6 1.8
execute if score heat ht_day matches 70 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.amethyst_block.chime block @a ~ ~ ~ 1.6 1.8
execute if score heat ht_day matches 76 positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.amethyst_block.chime block @a ~ ~ ~ 1.6 1.8
execute if score heat ht_day matches 80.. run return run function {{own:day/whet/spoilt}}
schedule function {{own:day/whet/tick}} 1t
