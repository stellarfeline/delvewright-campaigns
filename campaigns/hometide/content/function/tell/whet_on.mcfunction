# Wait for it to sing...
scoreboard objectives add ht_tell dummy
scoreboard players set whet-on ht_tell 1
schedule function {{own:tell/whet_on_said}} 3t
