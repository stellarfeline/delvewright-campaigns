scoreboard players set on ht_day 1
scoreboard players set heat ht_day 0
execute positioned {{pos:anchor/forge-anvil}} run playsound minecraft:item.trident.hit_ground block @a ~ ~ ~ 1 1.2
execute positioned {{pos:anchor/forge-anvil}} run title @a[distance=..12] actionbar "Wait for it to sing..."
function {{own:day/whet/tick}}
