# It thinks dinner is over.
scoreboard objectives add ht_tell dummy
scoreboard players set dazed ht_tell 1
schedule function {{own:tell/dazed_said}} 3t
