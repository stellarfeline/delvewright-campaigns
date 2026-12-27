# breakfast/morning: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add breakfast/morning_t ht_day 1
execute if score breakfast/morning_t ht_day matches 0 run function {{own:day/strike}}
execute if score breakfast/morning_t ht_day matches 0 run function {{own:day/breakfast/chair}}
execute if score breakfast/morning_t ht_day matches 0 run function {{own:day/breakfast/cat_home}}
execute if score breakfast/morning_t ht_day matches 0 run function {{own:day/free}}
execute if score breakfast/morning_t ht_day matches 0 run function {{own:day/breakfast/lamps_out}}
execute if score breakfast/morning_t ht_day matches ..240 run schedule function {{own:day/breakfast/morning_tick}} 1t
