# breakfast/beside: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set breakfast/beside_t ht_day -1
function {{own:day/breakfast/beside_tick}}
