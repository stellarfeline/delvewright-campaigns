scoreboard players set lying ht_night 0
execute if score {{score:flag/guest-felled}} matches 1 unless score {{score:state/guest}} matches 1..3 unless score {{score:state/guest}} matches 5 run scoreboard players set lying ht_night 1
execute unless score lying ht_night matches 1 run return 0
schedule function {{own:night/guest/breathes}} 20t
execute positioned {{pos:anchor/node-quay}} if entity @a[distance=..64,gamemode=adventure] run scoreboard players add down ht_night 1
execute if score down ht_night matches 45..90 positioned {{pos:anchor/guest-stand}} run playsound minecraft:entity.warden.heartbeat hostile @a ~ ~4 ~ 6 0.5
execute if score down ht_night matches 90.. positioned {{pos:anchor/guest-stand}} run playsound minecraft:entity.warden.heartbeat hostile @a ~ ~4 ~ 6 0.9
execute if score down ht_night matches 45.. positioned {{pos:anchor/guest-stand}} run particle minecraft:bubble_column_up ~ ~8 ~ 5 0.3 6 0.1 60 force
scoreboard players set there ht_night 0
execute if entity @a[gamemode=!spectator,x=115.6,dx=4.8,y=62.8,dy=4.2,z=483,dz=12.6] unless entity @a[gamemode=!spectator,x=-4000,dx=4114.6,y=-60,dy=379,z=-4000,dz=7999] unless entity @a[gamemode=!spectator,x=121.4,dx=3877.6,y=-60,dy=379,z=-4000,dz=7999] unless entity @a[gamemode=!spectator,x=-4000,dx=7999,y=-60,dy=121.8,z=-4000,dz=7999] unless entity @a[gamemode=!spectator,x=-4000,dx=7999,y=68,dy=251,z=-4000,dz=7999] unless entity @a[gamemode=!spectator,x=-4000,dx=7999,y=-60,dy=379,z=-4000,dz=4482] unless entity @a[gamemode=!spectator,x=-4000,dx=7999,y=-60,dy=379,z=496.6,dz=3502.4] run scoreboard players set there ht_night 1
execute if score there ht_night matches 1 run scoreboard players add aboard ht_night 1
execute unless score there ht_night matches 1 run scoreboard players set aboard ht_night 0
execute unless score there ht_night matches 1 run title @a[gamemode=adventure,x=114,y=62,z=481,dx=9,dy=5,dz=17] actionbar "The boat leaves when everybody is aboard."
execute if score aboard ht_night matches 1 run title @a actionbar "Everybody is aboard."
scoreboard players set there ht_night 0
execute if entity @a[gamemode=!spectator,x=104.8,dx=3.4,y=64.3,dy=2.7,z=459.4,dz=1.4] unless entity @a[gamemode=!spectator,x=-4000,dx=4103.8,y=-60,dy=379,z=-4000,dz=7999] unless entity @a[gamemode=!spectator,x=109.2,dx=3889.8,y=-60,dy=379,z=-4000,dz=7999] unless entity @a[gamemode=!spectator,x=-4000,dx=7999,y=-60,dy=123.3,z=-4000,dz=7999] unless entity @a[gamemode=!spectator,x=-4000,dx=7999,y=68,dy=251,z=-4000,dz=7999] unless entity @a[gamemode=!spectator,x=-4000,dx=7999,y=-60,dy=379,z=-4000,dz=4458.4] unless entity @a[gamemode=!spectator,x=-4000,dx=7999,y=-60,dy=379,z=461.8,dz=3537.2] run scoreboard players set there ht_night 1
execute if score there ht_night matches 1 run scoreboard players add in-the-chairs ht_night 1
execute unless score there ht_night matches 1 run scoreboard players set in-the-chairs ht_night 0
execute unless score there ht_night matches 1 run title @a[gamemode=adventure,x=103,y=63,z=457,dx=8,dy=4,dz=7] actionbar "A chair each. Step up onto one, all of you."
execute if score in-the-chairs ht_night matches 1 run title @a actionbar "Everybody has a chair."
