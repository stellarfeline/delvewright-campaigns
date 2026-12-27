execute as {{body:wave/guest}} store result score hp ht_night run data get entity @s Health
scoreboard players set owed ht_night 300
scoreboard players operation owed ht_night -= hp ht_night
execute if score owed ht_night matches ..9 run scoreboard players set owed ht_night 0
scoreboard players set lost ht_night 0
scoreboard players set far ht_night 1
scoreboard players set ashore ht_night 0
execute positioned {{pos:anchor/guest-shore}} if entity @a[distance=..72,gamemode=adventure] run scoreboard players set far ht_night 0
execute at {{body:wave/guest}} run particle minecraft:splash ~ ~3 ~ 2.6 3 2.6 0.2 500 force
execute at {{body:wave/guest}} run playsound minecraft:entity.generic.splash hostile @a ~ ~ ~ 2 0.5
function {{own:night/guest/gone}}
