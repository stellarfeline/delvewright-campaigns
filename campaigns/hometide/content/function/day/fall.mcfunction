# fall: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set fall_t ht_day -1
function {{own:day/fall_tick}}
