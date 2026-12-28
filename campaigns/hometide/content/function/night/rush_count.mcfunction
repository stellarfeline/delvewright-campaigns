execute unless score rush ht_night matches 1 run return 0
scoreboard players set left ht_night 0
scoreboard players set standing ht_night 0
scoreboard players set owed ht_night 0
scoreboard players set group ht_night 0
# Whoever was sent is owed until the count of the living has them.
execute if score owe-rush-west ht_night matches 2 if score {{score:state/up-rush-west}} matches 1.. run scoreboard players set owe-rush-west ht_night 0
execute if score owe-rush-west ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-rush-west ht_night 0
execute if score owe-rush-east ht_night matches 2 if score {{score:state/up-rush-east}} matches 1.. run scoreboard players set owe-rush-east ht_night 0
execute if score owe-rush-east ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-rush-east ht_night 0
execute if score owe-rush-town ht_night matches 2 if score {{score:state/up-rush-town}} matches 1.. run scoreboard players set owe-rush-town ht_night 0
execute if score owe-rush-town ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-rush-town ht_night 0
execute if score owe-late-upstairs ht_night matches 2 if score {{score:state/up-late-upstairs}} matches 1.. run scoreboard players set owe-late-upstairs ht_night 0
execute if score owe-late-upstairs ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-upstairs ht_night 0
execute if score owe-late-cooper ht_night matches 2 if score {{score:state/up-late-cooper}} matches 1.. run scoreboard players set owe-late-cooper ht_night 0
execute if score owe-late-cooper ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-cooper ht_night 0
execute if score owe-late-netloft ht_night matches 2 if score {{score:state/up-late-netloft}} matches 1.. run scoreboard players set owe-late-netloft ht_night 0
execute if score owe-late-netloft ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-netloft ht_night 0
execute if score owe-late-eaves ht_night matches 2 if score {{score:state/up-late-eaves}} matches 1.. run scoreboard players set owe-late-eaves ht_night 0
execute if score owe-late-eaves ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-eaves ht_night 0
execute if score owe-late-road ht_night matches 2 if score {{score:state/up-late-road}} matches 1.. run scoreboard players set owe-late-road ht_night 0
execute if score owe-late-road ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-road ht_night 0
execute if score owe-late-road-high ht_night matches 2 if score {{score:state/up-late-road-high}} matches 1.. run scoreboard players set owe-late-road-high ht_night 0
execute if score owe-late-road-high ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-road-high ht_night 0
execute if score owe-late-nave ht_night matches 2 if score {{score:state/up-late-nave}} matches 1.. run scoreboard players set owe-late-nave ht_night 0
execute if score owe-late-nave ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-nave ht_night 0
execute if score owe-late-stair ht_night matches 2 if score {{score:state/up-late-stair}} matches 1.. run scoreboard players set owe-late-stair ht_night 0
execute if score owe-late-stair ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-stair ht_night 0
execute if score owe-late-gate ht_night matches 2 if score {{score:state/up-late-gate}} matches 1.. run scoreboard players set owe-late-gate ht_night 0
execute if score owe-late-gate ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-gate ht_night 0
execute if score owe-late-tower ht_night matches 2 if score {{score:state/up-late-tower}} matches 1.. run scoreboard players set owe-late-tower ht_night 0
execute if score owe-late-tower ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-tower ht_night 0
execute if score owe-late-yard ht_night matches 2 if score {{score:state/up-late-yard}} matches 1.. run scoreboard players set owe-late-yard ht_night 0
execute if score owe-late-yard ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-yard ht_night 0
execute if score owe-late-home ht_night matches 2 if score {{score:state/up-late-home}} matches 1.. run scoreboard players set owe-late-home ht_night 0
execute if score owe-late-home ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-home ht_night 0
execute if score owe-late-mud ht_night matches 2 if score {{score:state/up-late-mud}} matches 1.. run scoreboard players set owe-late-mud ht_night 0
execute if score owe-late-mud ht_night matches 2 if score age ht_night matches 8.. run scoreboard players set owe-late-mud ht_night 0
# Those standing, and those still to come: as many as the game will send for a party of this size.
execute store result score some ht_night run scoreboard players get {{score:state/up-upstairs}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-cooper}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-netloft}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-eaves}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-road}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-road-high}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-nave}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-stair}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-gate}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-tower}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-yard}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-home}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-mud}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-rush-west}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-rush-east}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-rush-town}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-upstairs}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-cooper}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-netloft}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-eaves}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-road}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-road-high}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-nave}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-stair}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-gate}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-tower}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-yard}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-home}}
scoreboard players operation standing ht_night += some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-late-mud}}
scoreboard players operation standing ht_night += some ht_night
execute store result score few ht_night if entity @a[tag=!dw_cutscene]
scoreboard players operation more ht_night = few ht_night
scoreboard players remove more ht_night 1
execute if score more ht_night matches ..-1 run scoreboard players set more ht_night 0
scoreboard players add few ht_night 2
execute if score owe-rush-west ht_night matches 1.. run scoreboard players add owed ht_night 4
execute if score owe-rush-west ht_night matches 1.. run scoreboard players operation owed ht_night += more ht_night
execute if score owe-rush-west ht_night matches 1.. run scoreboard players operation owed ht_night += more ht_night
execute if score owe-rush-east ht_night matches 1.. run scoreboard players add owed ht_night 4
execute if score owe-rush-east ht_night matches 1.. run scoreboard players operation owed ht_night += more ht_night
execute if score owe-rush-east ht_night matches 1.. run scoreboard players operation owed ht_night += more ht_night
execute if score owe-rush-town ht_night matches 1.. run scoreboard players add owed ht_night 4
execute if score owe-rush-town ht_night matches 1.. run scoreboard players operation owed ht_night += more ht_night
execute if score owe-rush-town ht_night matches 1.. run scoreboard players operation owed ht_night += more ht_night
execute if score owe-rush-town ht_night matches 1.. run scoreboard players operation owed ht_night += more ht_night
execute if score owe-late-upstairs ht_night matches 1.. run scoreboard players add owed ht_night 1
execute if score owe-late-cooper ht_night matches 1.. run scoreboard players add owed ht_night 1
execute if score owe-late-netloft ht_night matches 1.. run scoreboard players add owed ht_night 1
execute if score owe-late-eaves ht_night matches 1.. run scoreboard players add owed ht_night 2
execute if score owe-late-road ht_night matches 1.. run scoreboard players add owed ht_night 2
execute if score owe-late-road-high ht_night matches 1.. run scoreboard players add owed ht_night 2
execute if score owe-late-nave ht_night matches 1.. run scoreboard players add owed ht_night 3
execute if score owe-late-nave ht_night matches 1.. run scoreboard players operation owed ht_night += more ht_night
execute if score owe-late-stair ht_night matches 1.. run scoreboard players add owed ht_night 3
execute if score owe-late-gate ht_night matches 1.. run scoreboard players add owed ht_night 3
execute if score owe-late-gate ht_night matches 1.. run scoreboard players operation owed ht_night += more ht_night
execute if score owe-late-tower ht_night matches 1.. run scoreboard players add owed ht_night 2
execute if score owe-late-yard ht_night matches 1.. run scoreboard players add owed ht_night 2
execute if score owe-late-home ht_night matches 1.. run scoreboard players add owed ht_night 2
execute if score owe-late-home ht_night matches 1.. run scoreboard players operation owed ht_night += more ht_night
execute if score owe-late-mud ht_night matches 1.. run scoreboard players add owed ht_night 3
execute if score owe-late-mud ht_night matches 1.. run scoreboard players operation owed ht_night += more ht_night
scoreboard players operation left ht_night += standing ht_night
scoreboard players operation left ht_night += owed ht_night
# The next group is the first with somebody owed. It comes when few still stand, or after a while; and only to a party that is there.
execute if score owe-late-nave ht_night matches 1 run scoreboard players set group ht_night 5
execute if score owe-late-stair ht_night matches 1 run scoreboard players set group ht_night 5
execute if score owe-late-mud ht_night matches 1 run scoreboard players set group ht_night 5
execute if score owe-late-upstairs ht_night matches 1 run scoreboard players set group ht_night 4
execute if score owe-late-cooper ht_night matches 1 run scoreboard players set group ht_night 4
execute if score owe-late-netloft ht_night matches 1 run scoreboard players set group ht_night 4
execute if score owe-late-eaves ht_night matches 1 run scoreboard players set group ht_night 4
execute if score owe-late-road ht_night matches 1 run scoreboard players set group ht_night 4
execute if score owe-late-road-high ht_night matches 1 run scoreboard players set group ht_night 4
execute if score owe-late-gate ht_night matches 1 run scoreboard players set group ht_night 4
execute if score owe-late-tower ht_night matches 1 run scoreboard players set group ht_night 4
execute if score owe-late-yard ht_night matches 1 run scoreboard players set group ht_night 4
execute if score owe-late-home ht_night matches 1 run scoreboard players set group ht_night 4
execute if score owe-rush-east ht_night matches 1 run scoreboard players set group ht_night 3
execute if score owe-rush-town ht_night matches 1 run scoreboard players set group ht_night 2
execute if score owe-rush-west ht_night matches 1 run scoreboard players set group ht_night 1
scoreboard players add age ht_night 1
scoreboard players set next ht_night 0
execute if score age ht_night matches 8.. if score standing ht_night <= few ht_night run scoreboard players set next ht_night 1
execute if score age ht_night matches 36.. run scoreboard players set next ht_night 1
execute positioned {{pos:anchor/fire-quay}} unless entity @a[distance=..45,gamemode=adventure] run scoreboard players set next ht_night 0
execute store result bossbar hometide:left value run scoreboard players get left ht_night
bossbar set hometide:left name [{"translate": "delve.hometide.obj.the-rush.the-last-of-them.title", "fallback": "Defeat the townsfolk still standing"},": ",{"score":{"name":"left","objective":"ht_night"}}]
bossbar set hometide:left players @a
# The last few, all of them sent and nobody else to come: whoever has lost the party is set after it again.
scoreboard objectives add ht_away dummy
scoreboard objectives add ht_called dummy
scoreboard players set @a ht_called 0
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/upstairs}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/cooper}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/netloft}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/eaves}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/road}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/road-high}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/nave}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/stair}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/gate}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/tower}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/yard}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/home}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/mud}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/rush-west}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/rush-east}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/rush-town}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-upstairs}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-cooper}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-netloft}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-eaves}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-road}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-road-high}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-nave}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-stair}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-gate}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-tower}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-yard}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-home}} at @s run function {{own:night/last_looks}}
execute if score left ht_night matches 1..12 if score owed ht_night matches 0 as {{body:wave/late-mud}} at @s run function {{own:night/last_looks}}
# `windows`: for how many half seconds nobody is left but those at a window, where no blade reaches.
scoreboard players operation street ht_night = left ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-upstairs}}
scoreboard players operation street ht_night -= some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-cooper}}
scoreboard players operation street ht_night -= some ht_night
execute store result score some ht_night run scoreboard players get {{score:state/up-netloft}}
scoreboard players operation street ht_night -= some ht_night
execute if score left ht_night matches 1.. if score street ht_night matches 0 run scoreboard players add windows ht_night 1
execute unless score street ht_night matches 0 run scoreboard players set windows ht_night 0
# `south`: for how many half seconds the last four or fewer are left and nobody of the party is up in the town.
execute if score left ht_night matches 1..4 run scoreboard players add south ht_night 1
execute unless score left ht_night matches 1..4 run scoreboard players set south ht_night 0
execute positioned {{pos:anchor/rack-1}} positioned ~-200 ~-100 ~-250 if entity @a[dx=400,dy=250,dz=399] run scoreboard players set south ht_night 0
schedule function {{own:night/rush_count}} 10t
