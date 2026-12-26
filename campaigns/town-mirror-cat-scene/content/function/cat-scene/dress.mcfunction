# The table filled again: chairs, guests, Maren.
scoreboard objectives add mcs dummy
function {{own:cat-scene/strike}}
execute positioned {{pos:anchor/base}} run summon minecraft:item_display ~ ~ ~ {Tags:["mcs","mcs_seat_bernt"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:item_display,tag=mcs_seat_bernt,limit=1] ~-3 ~-0.52 ~-2.78 0 0
execute positioned {{pos:anchor/base}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/town-mirror-cat-scene/bernt-smiling",model:"wide"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,pose:"standing",Tags:["mcs","mcs_bernt"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_bernt,limit=1] ~-3 ~-0.52 ~-2.78 0 0
ride @e[type=minecraft:mannequin,tag=mcs_bernt,limit=1] mount @e[type=minecraft:item_display,tag=mcs_seat_bernt,limit=1]
execute positioned {{pos:anchor/base}} run summon minecraft:item_display ~ ~ ~ {Tags:["mcs","mcs_seat_elin"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:item_display,tag=mcs_seat_elin,limit=1] ~2 ~-0.52 ~-2.78 0 0
execute positioned {{pos:anchor/base}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/town-mirror-cat-scene/elin-smiling",model:"slim"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,pose:"standing",Tags:["mcs","mcs_elin"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_elin,limit=1] ~2 ~-0.52 ~-2.78 0 0
ride @e[type=minecraft:mannequin,tag=mcs_elin,limit=1] mount @e[type=minecraft:item_display,tag=mcs_seat_elin,limit=1]
execute positioned {{pos:anchor/base}} run summon minecraft:item_display ~ ~ ~ {Tags:["mcs","mcs_seat_kettil"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:item_display,tag=mcs_seat_kettil,limit=1] ~5 ~-0.52 ~-2.78 0 0
execute positioned {{pos:anchor/base}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/town-mirror-cat-scene/kettil-smiling",model:"wide"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,pose:"standing",Tags:["mcs","mcs_kettil"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_kettil,limit=1] ~5 ~-0.52 ~-2.78 0 0
ride @e[type=minecraft:mannequin,tag=mcs_kettil,limit=1] mount @e[type=minecraft:item_display,tag=mcs_seat_kettil,limit=1]
execute positioned {{pos:anchor/base}} run summon minecraft:item_display ~ ~ ~ {Tags:["mcs","mcs_seat_magnhild"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:item_display,tag=mcs_seat_magnhild,limit=1] ~8 ~-0.52 ~-2.78 0 0
execute positioned {{pos:anchor/base}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/town-mirror-cat-scene/magnhild-smiling",model:"slim"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,pose:"standing",Tags:["mcs","mcs_magnhild"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_magnhild,limit=1] ~8 ~-0.52 ~-2.78 0 0
ride @e[type=minecraft:mannequin,tag=mcs_magnhild,limit=1] mount @e[type=minecraft:item_display,tag=mcs_seat_magnhild,limit=1]
execute positioned {{pos:anchor/base}} run summon minecraft:item_display ~ ~ ~ {Tags:["mcs","mcs_seat_oskar"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:item_display,tag=mcs_seat_oskar,limit=1] ~11 ~-0.52 ~-2.78 0 0
execute positioned {{pos:anchor/base}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/town-mirror-cat-scene/oskar-smiling",model:"wide"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,pose:"standing",Tags:["mcs","mcs_oskar"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_oskar,limit=1] ~11 ~-0.52 ~-2.78 0 0
ride @e[type=minecraft:mannequin,tag=mcs_oskar,limit=1] mount @e[type=minecraft:item_display,tag=mcs_seat_oskar,limit=1]
execute positioned {{pos:anchor/base}} run summon minecraft:item_display ~ ~ ~ {Tags:["mcs","mcs_seat_runa"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:item_display,tag=mcs_seat_runa,limit=1] ~-6 ~-0.52 ~2.78 0 0
execute positioned {{pos:anchor/base}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/town-mirror-cat-scene/runa-smiling",model:"slim"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,pose:"standing",Tags:["mcs","mcs_runa"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_runa,limit=1] ~-6 ~-0.52 ~2.78 180 0
ride @e[type=minecraft:mannequin,tag=mcs_runa,limit=1] mount @e[type=minecraft:item_display,tag=mcs_seat_runa,limit=1]
execute positioned {{pos:anchor/base}} run summon minecraft:item_display ~ ~ ~ {Tags:["mcs","mcs_seat_vidar"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:item_display,tag=mcs_seat_vidar,limit=1] ~-3 ~-0.52 ~2.78 0 0
execute positioned {{pos:anchor/base}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/town-mirror-cat-scene/vidar-smiling",model:"wide"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,pose:"standing",Tags:["mcs","mcs_vidar"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_vidar,limit=1] ~-3 ~-0.52 ~2.78 180 0
ride @e[type=minecraft:mannequin,tag=mcs_vidar,limit=1] mount @e[type=minecraft:item_display,tag=mcs_seat_vidar,limit=1]
execute positioned {{pos:anchor/base}} run summon minecraft:item_display ~ ~ ~ {Tags:["mcs","mcs_seat_inga"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:item_display,tag=mcs_seat_inga,limit=1] ~11 ~-0.52 ~2.78 0 0
execute positioned {{pos:anchor/base}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/town-mirror-cat-scene/inga-smiling",model:"slim"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,pose:"standing",Tags:["mcs","mcs_inga"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_inga,limit=1] ~11 ~-0.52 ~2.78 180 0
ride @e[type=minecraft:mannequin,tag=mcs_inga,limit=1] mount @e[type=minecraft:item_display,tag=mcs_seat_inga,limit=1]
execute positioned {{pos:anchor/base}} run summon minecraft:mannequin ~ ~ ~ {profile:{texture:"delvewright:npc/town-mirror-cat-scene/agathe-smiling",model:"slim"},immovable:1b,Invulnerable:1b,Silent:1b,NoGravity:1b,hide_description:1b,pose:"standing",Tags:["mcs","mcs_agathe"]}
execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.95 0 0
rotate @e[type=minecraft:mannequin,tag=mcs_bernt,limit=1] -35.7 2.5
rotate @e[type=minecraft:mannequin,tag=mcs_elin,limit=1] 47.2 2.1
rotate @e[type=minecraft:mannequin,tag=mcs_kettil,limit=1] 65.1 1.3
rotate @e[type=minecraft:mannequin,tag=mcs_magnhild,limit=1] 72.8 0.9
rotate @e[type=minecraft:mannequin,tag=mcs_oskar,limit=1] 77.0 0.7
rotate @e[type=minecraft:mannequin,tag=mcs_runa,limit=1] -119.1 1.5
rotate @e[type=minecraft:mannequin,tag=mcs_vidar,limit=1] -144.3 2.5
rotate @e[type=minecraft:mannequin,tag=mcs_inga,limit=1] 103.0 0.7
