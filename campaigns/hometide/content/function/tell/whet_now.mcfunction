# Now!
scoreboard objectives add ht_tell dummy
scoreboard players set whet-now ht_tell 1
schedule function {{own:tell/whet_now_said}} 3t
