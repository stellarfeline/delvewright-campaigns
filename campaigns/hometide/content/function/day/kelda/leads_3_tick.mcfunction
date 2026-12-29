# kelda/leads_3: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_3_t ht_day 1
execute if score kelda/leads_3_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_3_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_3_t ht_day matches 32 run function {{own:day/kelda/prints_3_0}}
execute if score kelda/leads_3_t ht_day matches 81 run function {{own:day/kelda/prints_3_1}}
execute if score kelda/leads_3_t ht_day matches 130 run function {{own:day/kelda/prints_3_2}}
execute if score kelda/leads_3_t ht_day matches 179 run function {{own:day/kelda/prints_3_3}}
execute if score kelda/leads_3_t ht_day matches 227 run function {{own:day/kelda/prints_3_4}}
execute if score kelda/leads_3_t ht_day matches 276 run function {{own:day/kelda/prints_3_5}}
execute if score kelda/leads_3_t ht_day matches 325 run function {{own:day/kelda/prints_3_6}}
execute if score kelda/leads_3_t ht_day matches ..357 run schedule function {{own:day/kelda/leads_3_tick}} 1t
