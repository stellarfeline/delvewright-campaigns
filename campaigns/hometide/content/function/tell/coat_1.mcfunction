# The weed is gone. There is stone underneath.
scoreboard objectives add ht_tell dummy
scoreboard players set coat-1 ht_tell 1
schedule function {{own:tell/coat_1_said}} 3t
