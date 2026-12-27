# served_short: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set served_short_t ht_day -1
function {{own:day/served_short_tick}}
