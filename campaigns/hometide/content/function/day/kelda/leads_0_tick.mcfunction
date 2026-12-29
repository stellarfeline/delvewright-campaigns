# kelda/leads_0: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add kelda/leads_0_t ht_day 1
execute if score kelda/leads_0_t ht_day matches 0 run scoreboard players set kelda-lead ht_day 0
execute if score kelda/leads_0_t ht_day matches 0 run scoreboard players set kelda-near ht_day 0
execute if score kelda/leads_0_t ht_day matches 32 run function {{own:day/kelda/prints_0_0}}
execute if score kelda/leads_0_t ht_day matches ..50 run schedule function {{own:day/kelda/leads_0_tick}} 1t
