# breakfast/smell: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set breakfast/smell_t ht_day -1
function {{own:day/breakfast/smell_tick}}
