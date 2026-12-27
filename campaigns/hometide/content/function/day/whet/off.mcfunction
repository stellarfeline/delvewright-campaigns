scoreboard players set on ht_day 0
execute if score heat ht_day matches 1..39 positioned {{pos:anchor/forge-anvil}} run title @a[distance=..12] actionbar "Too soon. Lay it on again."
execute if score heat ht_day matches 1..39 run return 0
scoreboard players add blades ht_day 1
execute positioned {{pos:anchor/forge-anvil}} run playsound minecraft:block.anvil.use block @a ~ ~ ~ 0.5 1.8
execute if score blades ht_day matches 1 positioned {{pos:anchor/forge-anvil}} run title @a[distance=..12] actionbar "That's an edge. 3 to go."
execute if score blades ht_day matches 2 positioned {{pos:anchor/forge-anvil}} run title @a[distance=..12] actionbar "That's an edge. 2 to go."
execute if score blades ht_day matches 3 positioned {{pos:anchor/forge-anvil}} run title @a[distance=..12] actionbar "That's an edge. 1 to go."
execute if score blades ht_day matches 4 positioned {{pos:anchor/forge-anvil}} run title @a[distance=..12] actionbar "That's the last of them."
