# One chair each. Step up onto one, all of you.
scoreboard objectives add ht_tell dummy
scoreboard players set in-the-chairs-waits ht_tell 1
schedule function {{own:tell/in_the_chairs_waits_said}} 3t
