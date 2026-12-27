# The stone is gone. Now it is only the Guest.
scoreboard objectives add ht_tell dummy
scoreboard players set coat-0 ht_tell 1
schedule function {{own:tell/coat_0_said}} 3t
