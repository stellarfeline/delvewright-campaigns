# Whoever has left the picture, five ticks later. If the server stopped in between, not all of them are back yet when this is called: once more, then.
kill @e[type=!minecraft:player,tag=ht_body,tag=ht_away]
schedule function {{own:day/swept_late}} 200t
