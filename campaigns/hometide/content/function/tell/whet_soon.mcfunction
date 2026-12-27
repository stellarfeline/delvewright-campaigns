# Too soon. Lay it on again.
scoreboard objectives add ht_tell dummy
scoreboard players set whet-soon ht_tell 1
schedule function {{own:tell/whet_soon_said}} 3t
