# Everybody has a chair.
scoreboard objectives add ht_tell dummy
scoreboard players set in-the-chairs ht_tell 1
schedule function {{own:tell/in_the_chairs_said}} 3t
