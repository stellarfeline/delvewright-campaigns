# landing_short: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set landing_short_t ht_day -1
function {{own:day/landing_short_tick}}
