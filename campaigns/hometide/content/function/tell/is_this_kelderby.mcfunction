# "Hello! Is this Kelderby?"
scoreboard objectives add ht_tell dummy
scoreboard players set is-this-kelderby ht_tell 1
schedule function {{own:tell/is_this_kelderby_said}} 3t
