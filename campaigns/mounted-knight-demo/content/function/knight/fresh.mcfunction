scoreboard objectives add kd dummy
scoreboard objectives add kd_wound dummy
scoreboard objectives add kd_high dummy
scoreboard objectives add kd_guard dummy
scoreboard objectives add kd_slot dummy
scoreboard objectives add kd_ask dummy
scoreboard players set #3600 kd 3600
scoreboard players add #fresh kd 1
kill @e[tag=kd,type=!minecraft:player]
execute positioned {{pos:anchor/node-field}} run summon minecraft:marker ~ ~ ~ {Tags:["kd","kd_root"]}
execute positioned {{pos:anchor/node-field}} run summon minecraft:marker ~ ~ ~ {Tags:["kd","kd_beat"]}
execute positioned {{pos:anchor/node-field}} run summon minecraft:marker ~ ~ ~ {Tags:["kd","kd_aim"]}
execute positioned {{pos:anchor/node-field}} run summon minecraft:marker ~ ~ ~ {Tags:["kd","kd_mark"]}
execute positioned {{pos:anchor/node-field}} run summon minecraft:marker ~ ~ ~ {Tags:["kd","kd_seen1"]}
execute positioned {{pos:anchor/node-field}} run summon minecraft:marker ~ ~ ~ {Tags:["kd","kd_seen2"]}
execute positioned {{pos:anchor/node-field}} run summon minecraft:horse ~ ~ ~ {Tags:["kd","kd_horse"],NoAI:1b,Silent:1b,Tame:1b,PersistenceRequired:1b,Variant:4,Health:1024f,attributes:[{id:"minecraft:max_health",base:1024},{id:"minecraft:scale",base:1.3},{id:"minecraft:knockback_resistance",base:1}],equipment:{body:{id:"minecraft:netherite_horse_armor",count:1,components:{"minecraft:attribute_modifiers":[]}},saddle:{id:"minecraft:saddle",count:1}}}
execute positioned {{pos:anchor/node-field}} run summon minecraft:armor_stand ~ ~ ~ {Tags:["kd","kd_rider"],Marker:1b,NoGravity:1b,NoBasePlate:1b,ShowArms:1b,Silent:1b,Invulnerable:1b,DisabledSlots:4144959,attributes:[{id:"minecraft:scale",base:1.3}],equipment:{head:{id:"minecraft:netherite_helmet",count:1,components:{"minecraft:attribute_modifiers":[],"minecraft:trim":{pattern:"minecraft:silence",material:"minecraft:gold"}}},chest:{id:"minecraft:netherite_chestplate",count:1,components:{"minecraft:attribute_modifiers":[],"minecraft:trim":{pattern:"minecraft:silence",material:"minecraft:gold"}}},legs:{id:"minecraft:netherite_leggings",count:1,components:{"minecraft:attribute_modifiers":[],"minecraft:trim":{pattern:"minecraft:ward",material:"minecraft:gold"}}},feet:{id:"minecraft:netherite_boots",count:1,components:{"minecraft:attribute_modifiers":[],"minecraft:trim":{pattern:"minecraft:ward",material:"minecraft:gold"}}}}}
execute positioned {{pos:anchor/node-field}} run summon minecraft:item_display ~ ~ ~ {Tags:["kd","kd_weapon"],item:{id:"minecraft:netherite_spear",count:1},item_display:"none",teleport_duration:3,view_range:3f}
ride @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] mount @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary]
execute positioned {{pos:anchor/node-field}} run summon minecraft:pig ~ ~ ~ {Tags:["kd","kd_flesh","kd_barrel"],NoAI:1b,Silent:1b,NoGravity:1b,PersistenceRequired:1b,Health:1024f,attributes:[{id:"minecraft:max_health",base:1024},{id:"minecraft:scale",base:2.33},{id:"minecraft:knockback_resistance",base:1}],active_effects:[{id:"minecraft:invisibility",amplifier:0b,duration:-1,show_particles:0b}]}
execute positioned {{pos:anchor/node-field}} run summon minecraft:bat ~ ~ ~ {Tags:["kd","kd_flesh","kd_neck"],NoAI:1b,Silent:1b,NoGravity:1b,PersistenceRequired:1b,Health:1024f,BatFlags:0b,attributes:[{id:"minecraft:max_health",base:1024},{id:"minecraft:scale",base:2},{id:"minecraft:knockback_resistance",base:1}],active_effects:[{id:"minecraft:invisibility",amplifier:0b,duration:-1,show_particles:0b}]}
execute positioned {{pos:anchor/node-field}} run summon minecraft:bat ~ ~ ~ {Tags:["kd","kd_flesh","kd_rump"],NoAI:1b,Silent:1b,NoGravity:1b,PersistenceRequired:1b,Health:1024f,BatFlags:0b,attributes:[{id:"minecraft:max_health",base:1024},{id:"minecraft:scale",base:1.8},{id:"minecraft:knockback_resistance",base:1}],active_effects:[{id:"minecraft:invisibility",amplifier:0b,duration:-1,show_particles:0b}]}
execute positioned {{pos:anchor/node-field}} run summon minecraft:bat ~ ~ ~ {Tags:["kd","kd_flesh","kd_man"],NoAI:1b,Silent:1b,NoGravity:1b,PersistenceRequired:1b,Health:1024f,BatFlags:0b,attributes:[{id:"minecraft:max_health",base:1024},{id:"minecraft:scale",base:2.6},{id:"minecraft:knockback_resistance",base:1}],active_effects:[{id:"minecraft:invisibility",amplifier:0b,duration:-1,show_particles:0b}]}
execute positioned {{pos:anchor/node-camp}} run tp @e[type=minecraft:marker,tag=kd_beat,limit=1,sort=arbitrary] ~ ~ ~-36 0 0
execute at @e[type=minecraft:marker,tag=kd_beat,limit=1,sort=arbitrary] run tp @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] ~13 ~ ~ 0 0
tp @e[type=minecraft:marker,tag=kd_seen1,limit=1,sort=arbitrary] @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary]
tp @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary]
tag @a remove kd_hit
tag @a remove kd_prey
tag @a remove kd_live
scoreboard players set @a kd_wound 0
scoreboard players set #state kd 0
scoreboard players set #t kd 0
scoreboard players set #blows kd 0
scoreboard players set #again kd 0
scoreboard players set #leapt kd 0
scoreboard players set #lost kd 0
scoreboard players set #thrown kd 0
scoreboard players set #loose kd 0
scoreboard players set #wound kd 0
scoreboard players set #off kd 0
scoreboard players set #far kd 0
scoreboard players set #hp kd 1600
bossbar add mounted-knight-demo:knight "The Mounted Knight"
bossbar set mounted-knight-demo:knight max 1600
bossbar set mounted-knight-demo:knight value 1600
bossbar set mounted-knight-demo:knight color red
bossbar set mounted-knight-demo:knight visible false
function {{own:knight/place}}
schedule function {{own:knight/tick}} 1t
