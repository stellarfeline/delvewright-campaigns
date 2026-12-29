# As the carrier, where they stand; over water or in the air, where they last stood.
execute if predicate hometide:stands unless block ~ ~ ~ minecraft:water run return run function {{own:night/sail/down}}
execute at @e[type=minecraft:marker,tag=ht_sail_good,limit=1] run function {{own:night/sail/down}}
