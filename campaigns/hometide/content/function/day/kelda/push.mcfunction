# kelda/push: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set kelda/push_t ht_day -1
function {{own:day/kelda/push_tick}}
