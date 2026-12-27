# Everybody is aboard.
scoreboard objectives add ht_tell dummy
scoreboard players set aboard ht_tell 1
schedule function {{own:tell/aboard_said}} 3t
