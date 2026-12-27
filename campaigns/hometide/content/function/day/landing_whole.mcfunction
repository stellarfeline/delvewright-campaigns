# landing_whole: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set landing_whole_t ht_day -1
function {{own:day/landing_whole_tick}}
