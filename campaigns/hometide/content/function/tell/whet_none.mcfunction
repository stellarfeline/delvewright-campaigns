# You have no dull one left. Ask the others.
scoreboard objectives add ht_tell dummy
scoreboard players set whet-none ht_tell 1
schedule function {{own:tell/whet_none_said}} 3t
