# breakfast/first: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set breakfast/first_t ht_day -1
function {{own:day/breakfast/first_tick}}
