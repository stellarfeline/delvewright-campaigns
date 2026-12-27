# The sea water runs off it. There is weed underneath.
scoreboard objectives add ht_tell dummy
scoreboard players set coat-2 ht_tell 1
schedule function {{own:tell/coat_2_said}} 3t
