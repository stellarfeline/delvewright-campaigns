# supper: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set supper_t ht_day -1
function {{own:day/supper_tick}}
