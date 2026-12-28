# dawn_whole: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set dawn_whole_t ht_day -1
function {{own:day/dawn_whole_tick}}
