# Two ticks of the fight.
execute unless score {{score:state/guest}} matches 2..3 run return run function {{own:night/guest/topples}}
schedule function {{own:night/guest/step}} 2t
scoreboard players set @a ht_bitten 0
function {{own:night/guest/tallies}}
execute unless entity {{body:wave/guest}} run return 0
scoreboard players add gait ht_night 1
scoreboard players add beam ht_night 2
execute if score beam ht_night matches 160.. run scoreboard players set beam ht_night 0
execute if score hold ht_night matches 1.. run scoreboard players remove hold ht_night 2
execute unless score hold ht_night matches 1.. run scoreboard players set held ht_night 0
execute if score ring ht_night matches 1.. run function {{own:night/guest/ring}}
execute if score wave ht_night matches 1.. run function {{own:night/guest/wave}}
execute as {{body:wave/guest}} at @s run function {{own:night/guest/walks}}
execute if score gait ht_night matches 10.. as {{body:wave/guest}} at @s run function {{own:night/guest/heeds}}
