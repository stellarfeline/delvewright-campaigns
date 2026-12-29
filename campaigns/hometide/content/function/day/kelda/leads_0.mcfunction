# kelda/leads_0: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set kelda/leads_0_t ht_day -1
function {{own:day/kelda/leads_0_tick}}
