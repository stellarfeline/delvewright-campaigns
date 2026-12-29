# Everybody takes a seat, in their own faces.
scoreboard objectives add ht_day dummy
function {{own:day/strike}}
execute positioned {{pos:anchor/table}} run summon minecraft:item_display ~ ~ ~ {Tags:["ht_day","ht_day_seat_elin","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:item_display,tag=ht_day_seat_elin,limit=1] ~-1 ~-0.52 ~-2.78 0 0
execute positioned {{pos:anchor/table}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/hometide/elin",model:"slim"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,Tags:["ht_day","ht_day_elin","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] ~-1 ~-0.52 ~-2.78 0 0
ride @e[type=minecraft:mannequin,tag=ht_day_elin,limit=1] mount @e[type=minecraft:item_display,tag=ht_day_seat_elin,limit=1]
execute positioned {{pos:anchor/table}} run summon minecraft:item_display ~ ~ ~ {Tags:["ht_day","ht_day_seat_oskar","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:item_display,tag=ht_day_seat_oskar,limit=1] ~4 ~-0.52 ~-2.78 0 0
execute positioned {{pos:anchor/table}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/hometide/oskar",model:"wide"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,Tags:["ht_day","ht_day_oskar","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] ~4 ~-0.52 ~-2.78 0 0
ride @e[type=minecraft:mannequin,tag=ht_day_oskar,limit=1] mount @e[type=minecraft:item_display,tag=ht_day_seat_oskar,limit=1]
execute positioned {{pos:anchor/table}} run summon minecraft:item_display ~ ~ ~ {Tags:["ht_day","ht_day_seat_vidar","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:item_display,tag=ht_day_seat_vidar,limit=1] ~7 ~-0.52 ~-2.78 0 0
execute positioned {{pos:anchor/table}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/hometide/vidar",model:"wide"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,Tags:["ht_day","ht_day_vidar","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] ~7 ~-0.52 ~-2.78 0 0
ride @e[type=minecraft:mannequin,tag=ht_day_vidar,limit=1] mount @e[type=minecraft:item_display,tag=ht_day_seat_vidar,limit=1]
execute positioned {{pos:anchor/table}} run summon minecraft:item_display ~ ~ ~ {Tags:["ht_day","ht_day_seat_magnhild","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:item_display,tag=ht_day_seat_magnhild,limit=1] ~10 ~-0.52 ~-2.78 0 0
execute positioned {{pos:anchor/table}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/hometide/magnhild",model:"slim"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,Tags:["ht_day","ht_day_magnhild","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] ~10 ~-0.52 ~-2.78 0 0
ride @e[type=minecraft:mannequin,tag=ht_day_magnhild,limit=1] mount @e[type=minecraft:item_display,tag=ht_day_seat_magnhild,limit=1]
execute positioned {{pos:anchor/table}} run summon minecraft:item_display ~ ~ ~ {Tags:["ht_day","ht_day_seat_bernt","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:item_display,tag=ht_day_seat_bernt,limit=1] ~13 ~-0.52 ~-2.78 0 0
execute positioned {{pos:anchor/table}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/hometide/bernt",model:"wide"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,Tags:["ht_day","ht_day_bernt","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] ~13 ~-0.52 ~-2.78 0 0
ride @e[type=minecraft:mannequin,tag=ht_day_bernt,limit=1] mount @e[type=minecraft:item_display,tag=ht_day_seat_bernt,limit=1]
execute positioned {{pos:anchor/table}} run summon minecraft:item_display ~ ~ ~ {Tags:["ht_day","ht_day_seat_sanna","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:item_display,tag=ht_day_seat_sanna,limit=1] ~-4 ~-0.52 ~2.78 0 0
execute positioned {{pos:anchor/table}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/hometide/sanna",model:"slim"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,Tags:["ht_day","ht_day_sanna","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] ~-4 ~-0.52 ~2.78 180 0
ride @e[type=minecraft:mannequin,tag=ht_day_sanna,limit=1] mount @e[type=minecraft:item_display,tag=ht_day_seat_sanna,limit=1]
execute positioned {{pos:anchor/table}} run summon minecraft:item_display ~ ~ ~ {Tags:["ht_day","ht_day_seat_torvald","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:item_display,tag=ht_day_seat_torvald,limit=1] ~-1 ~-0.52 ~2.78 0 0
execute positioned {{pos:anchor/table}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/hometide/torvald",model:"wide"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,Tags:["ht_day","ht_day_torvald","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] ~-1 ~-0.52 ~2.78 180 0
ride @e[type=minecraft:mannequin,tag=ht_day_torvald,limit=1] mount @e[type=minecraft:item_display,tag=ht_day_seat_torvald,limit=1]
execute positioned {{pos:anchor/table}} run summon minecraft:item_display ~ ~ ~ {Tags:["ht_day","ht_day_seat_inga","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:item_display,tag=ht_day_seat_inga,limit=1] ~13 ~-0.52 ~2.78 0 0
execute positioned {{pos:anchor/table}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/hometide/inga",model:"slim"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,Tags:["ht_day","ht_day_inga","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] ~13 ~-0.52 ~2.78 180 0
ride @e[type=minecraft:mannequin,tag=ht_day_inga,limit=1] mount @e[type=minecraft:item_display,tag=ht_day_seat_inga,limit=1]
execute positioned {{pos:anchor/table}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/hometide/hedda",model:"slim"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,Tags:["ht_day","ht_day_hedda","ht_body"]}
execute positioned {{pos:anchor/table}} run tp @e[type=minecraft:mannequin,tag=ht_day_hedda,limit=1] ~-6 ~-1 ~-2 -90 0
