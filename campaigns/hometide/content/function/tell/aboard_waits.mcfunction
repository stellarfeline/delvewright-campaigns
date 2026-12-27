# The boat leaves when everybody is aboard.
scoreboard objectives add ht_tell dummy
scoreboard players set aboard-waits ht_tell 1
schedule function {{own:tell/aboard_waits_said}} 3t
