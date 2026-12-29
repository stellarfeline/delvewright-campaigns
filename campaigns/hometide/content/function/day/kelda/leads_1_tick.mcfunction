# kelda/leads_1: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_1_t ht_day 1
execute if score kelda/leads_1_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_1_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_1_t ht_day matches 32 run function {{own:day/kelda/prints_1_0}}
execute if score kelda/leads_1_t ht_day matches 81 run function {{own:day/kelda/prints_1_1}}
execute if score kelda/leads_1_t ht_day matches 130 run function {{own:day/kelda/prints_1_2}}
execute if score kelda/leads_1_t ht_day matches 179 run function {{own:day/kelda/prints_1_3}}
execute if score kelda/leads_1_t ht_day matches ..224 run schedule function {{own:day/kelda/leads_1_tick}} 1t
