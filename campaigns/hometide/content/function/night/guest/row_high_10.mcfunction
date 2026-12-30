scoreboard players set in-roll-high-10 ht_night 0
execute positioned {{pos:anchor/roll-high-10}} positioned ~-2 ~-2 ~-1 if entity @e[type=minecraft:bat,tag=ht_hull,dx=4,dy=4,dz=2,limit=1] run scoreboard players set in-roll-high-10 ht_night 1
execute positioned {{pos:anchor/roll-high-10}} positioned ~-2 ~-2 ~-1 as {{body:wave/guest}} if entity @s[dx=4,dy=4,dz=2] at @s run scoreboard players set in-roll-high-10 ht_night 1
