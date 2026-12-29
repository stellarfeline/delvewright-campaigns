# The cat isn't here yet. Wait for her, then open it.
scoreboard objectives add ht_tell dummy
scoreboard players set too-soon ht_tell 1
schedule function {{own:tell/too_soon_said}} 3t
