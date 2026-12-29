# Every so many half seconds while she is after something: 0, and she asks for it.
scoreboard players add kelda-clock ht_day 1
execute if score kelda-clock ht_day matches 11.. run scoreboard players set kelda-clock ht_day 0
execute if score kelda-wants ht_day matches 1.. run schedule function {{own:day/kelda/asks}} 10t
