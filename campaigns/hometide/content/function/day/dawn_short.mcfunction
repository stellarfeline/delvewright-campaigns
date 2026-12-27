# dawn_short: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set dawn_short_t ht_day -1
function {{own:day/dawn_short_tick}}
