scoreboard players set in-lamp-2 ht_night 0
execute positioned {{pos:anchor/lamp-2}} positioned ~-4 ~-3 ~-4 if entity @e[type=minecraft:bat,tag=ht_hull,dx=8,dy=6,dz=8,limit=1] run scoreboard players set in-lamp-2 ht_night 1
execute positioned {{pos:anchor/lamp-2}} positioned ~-4 ~-3 ~-4 as {{body:wave/guest}} if entity @s[dx=8,dy=6,dz=8] at @s run scoreboard players set in-lamp-2 ht_night 1
