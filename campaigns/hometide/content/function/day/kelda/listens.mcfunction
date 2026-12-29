# Twice a second while she waits: is anybody near, here or farther on? Every four seconds she calls.
execute unless score kelda-lead ht_day matches 1.. run return 0
scoreboard players add kelda-call ht_day 1
execute if score kelda-lead ht_day matches 1..1 positioned {{pos:anchor/stop-courtyard}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..2 positioned {{pos:anchor/castle-gate}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..3 positioned {{pos:anchor/bridge}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..4 positioned {{pos:anchor/node-road-top}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..5 positioned {{pos:anchor/node-road-45}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..6 positioned {{pos:anchor/node-road-42}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..7 positioned {{pos:anchor/node-road-36}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..8 positioned {{pos:anchor/node-road-33}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..9 positioned {{pos:anchor/node-road-28}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..10 positioned {{pos:anchor/node-road-24}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..11 positioned {{pos:anchor/node-road-20}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..12 positioned {{pos:anchor/node-road-15}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..13 positioned {{pos:anchor/node-road-11}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..14 positioned {{pos:anchor/node-road-6}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..15 positioned {{pos:anchor/node-road-2}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..16 positioned {{pos:anchor/walk-1}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..17 positioned {{pos:anchor/node-street-3}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..18 positioned {{pos:anchor/node-flight-5}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..19 positioned {{pos:anchor/node-lane-5}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1..20 positioned {{pos:anchor/cat-spot}} if entity @a[gamemode=adventure,distance=..9] run scoreboard players set kelda-near ht_day 1
execute if score kelda-lead ht_day matches 1 if score kelda-call ht_day matches 8 positioned {{pos:anchor/stop-courtyard}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 2 if score kelda-call ht_day matches 8 positioned {{pos:anchor/castle-gate}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 3 if score kelda-call ht_day matches 8 positioned {{pos:anchor/bridge}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 4 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-top}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 5 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-45}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 6 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-42}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 7 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-36}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 8 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-33}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 9 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-28}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 10 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-24}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 11 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-20}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 12 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-15}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 13 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-11}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 14 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-6}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 15 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-road-2}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 16 if score kelda-call ht_day matches 8 positioned {{pos:anchor/walk-1}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 17 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-street-3}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 18 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-flight-5}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-lead ht_day matches 19 if score kelda-call ht_day matches 8 positioned {{pos:anchor/node-lane-5}} run playsound minecraft:entity.cat.stray_ambient neutral @a ~ ~ ~ 3 0.8
execute if score kelda-call ht_day matches 8.. run scoreboard players set kelda-call ht_day 0
schedule function {{own:day/kelda/listens}} 10t
