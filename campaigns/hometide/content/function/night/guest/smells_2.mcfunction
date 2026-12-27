scoreboard players remove dish-2 ht_night 1
execute unless score dish-2 ht_night matches 1.. run return 0
execute positioned {{pos:anchor/dish-2}} positioned ~-4 ~-4 ~-4 as {{body:wave/guest}} if entity @s[dx=8,dy=8,dz=8] at @s run return run function {{own:night/guest/eats_2}}
schedule function {{own:night/guest/smells_2}} 5t
