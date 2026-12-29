# kelda/leads_16: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_16_t ht_day 1
execute if score kelda/leads_16_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_16_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_16_t ht_day matches 32 run function {{own:day/kelda/prints_16_0}}
execute if score kelda/leads_16_t ht_day matches 81 run function {{own:day/kelda/prints_16_1}}
execute if score kelda/leads_16_t ht_day matches 130 run function {{own:day/kelda/prints_16_2}}
execute if score kelda/leads_16_t ht_day matches 179 run function {{own:day/kelda/prints_16_3}}
execute if score kelda/leads_16_t ht_day matches ..197 run schedule function {{own:day/kelda/leads_16_tick}} 1t
