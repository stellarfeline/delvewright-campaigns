# In the place of her who sat by the blanket, in the same tick.
execute positioned {{pos:anchor/stop-courtyard}} run summon minecraft:cat ~ ~ ~ {variant:"minecraft:british_shorthair",NoAI:1b,Silent:1b,Invulnerable:1b,NoGravity:1b,PersistenceRequired:1b,Sitting:0b,Tags:["ht_body","ht_day_leader"]}
execute positioned {{pos:anchor/stop-courtyard}} run tp @e[type=minecraft:cat,tag=ht_day_leader,limit=1] ~-7.00 ~0.00 ~13.00 -153 0
scoreboard objectives add ht_day dummy
scoreboard players set kelda-road ht_day 0
function {{own:day/kelda/road}}
