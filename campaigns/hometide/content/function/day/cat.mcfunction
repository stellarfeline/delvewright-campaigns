# The cat, on the party's own chair.
execute positioned {{pos:anchor/table}} run summon minecraft:cat ~ ~ ~ {variant:"minecraft:british_shorthair",NoAI:1b,Silent:1b,Invulnerable:1b,NoGravity:1b,PersistenceRequired:1b,Sitting:1b,Tags:["ht_day","ht_day_cat","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_cat,limit=1] ~-4 ~-0.5 ~-3.05 30 0
