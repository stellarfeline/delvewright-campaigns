# It bends down to the dish.
scoreboard objectives add ht_tell dummy
scoreboard players set eats ht_tell 1
schedule function {{own:tell/eats_said}} 3t
