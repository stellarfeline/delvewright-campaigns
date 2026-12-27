# breakfast/morning: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set breakfast/morning_t ht_day -1
function {{own:day/breakfast/morning_tick}}
