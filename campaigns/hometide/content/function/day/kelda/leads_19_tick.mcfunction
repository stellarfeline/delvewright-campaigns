# kelda/leads_19: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_19_t ht_day 1
execute if score kelda/leads_19_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_19_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_19_t ht_day matches 32 run function {{own:day/kelda/prints_19_0}}
execute if score kelda/leads_19_t ht_day matches 81 run function {{own:day/kelda/prints_19_1}}
execute if score kelda/leads_19_t ht_day matches 130 run function {{own:day/kelda/prints_19_2}}
execute if score kelda/leads_19_t ht_day matches 179 run function {{own:day/kelda/prints_19_3}}
execute if score kelda/leads_19_t ht_day matches 227 run function {{own:day/kelda/prints_19_4}}
execute if score kelda/leads_19_t ht_day matches ..250 run schedule function {{own:day/kelda/leads_19_tick}} 1t
