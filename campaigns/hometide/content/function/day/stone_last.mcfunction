# stone_last: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set stone_last_t ht_day -1
function {{own:day/stone_last_tick}}
