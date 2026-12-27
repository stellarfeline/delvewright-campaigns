# breakfast/third: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set breakfast/third_t ht_day -1
function {{own:day/breakfast/third_tick}}
