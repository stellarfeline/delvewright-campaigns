# breakfast/second: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set breakfast/second_t ht_day -1
function {{own:day/breakfast/second_tick}}
