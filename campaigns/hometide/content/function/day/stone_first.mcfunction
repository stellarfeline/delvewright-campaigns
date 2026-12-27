# stone_first: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set stone_first_t ht_day -1
function {{own:day/stone_first_tick}}
