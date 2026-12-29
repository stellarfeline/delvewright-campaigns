# Nobody who sat there stayed for the main course.
function {{own:day/strike}}
execute positioned {{pos:anchor/table}} run summon minecraft:cat ~ ~ ~ {variant:"minecraft:british_shorthair",NoAI:1b,Silent:1b,Invulnerable:1b,NoGravity:1b,PersistenceRequired:1b,Sitting:1b,Tags:["ht_day","ht_day_kelda","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:cat,tag=ht_day_kelda,limit=1] ~7.55 ~ ~0.78 72 0
