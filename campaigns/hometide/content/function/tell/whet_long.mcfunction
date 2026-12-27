# Too late. Lay it on again.
scoreboard objectives add ht_tell dummy
scoreboard players set whet-long ht_tell 1
schedule function {{own:tell/whet_long_said}} 3t
