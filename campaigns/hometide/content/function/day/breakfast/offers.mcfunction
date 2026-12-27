# breakfast/offers: from its first tick.
scoreboard objectives add ht_day dummy
scoreboard players set breakfast/offers_t ht_day -1
function {{own:day/breakfast/offers_tick}}
