execute unless score rush ht_night matches 1 run return 0
scoreboard players set left ht_night 0
execute store result score some ht_night run scoreboard players get {{score:state/up-rush-west}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-rush-east}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-rush-town}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-upstairs}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-cooper}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-netloft}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-eaves}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-road}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-road-high}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-nave}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-stair}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-gate}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-tower}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-yard}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-home}}
scoreboard players operation left ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-mud}}
scoreboard players operation left ht_night += some ht_night
execute store result bossbar hometide:left value run scoreboard players get left ht_night
bossbar set hometide:left name [{"translate": "delve.hometide.obj.the-rush.the-last-of-them.title", "fallback": "Defeat the townsfolk still standing"},": ",{"score":{"name":"left","objective":"ht_night"}}]
bossbar set hometide:left players @a
# `south`: for how many half seconds the last four or fewer are left and nobody of the party is up in the town.
execute if score left ht_night matches 1..4 run scoreboard players add south ht_night 1
execute unless score left ht_night matches 1..4 run scoreboard players set south ht_night 0
execute positioned {{pos:anchor/rack-1}} positioned ~-200 ~-100 ~-250 if entity @a[dx=400,dy=250,dz=399] run scoreboard players set south ht_night 0
schedule function {{own:night/rush_count}} 10t
