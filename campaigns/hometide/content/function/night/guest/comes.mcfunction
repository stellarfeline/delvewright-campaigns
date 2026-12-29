# It is ashore: what it looks like, and the clock of the fight.
scoreboard objectives add ht_night dummy
scoreboard players set hold ht_night 0
scoreboard players set held ht_night 0
scoreboard players set lost ht_night 0
scoreboard players set jaws ht_night 0
scoreboard players set blow ht_night 0
scoreboard players set shows ht_night 0
scoreboard players set last ht_night 0
scoreboard players set turns ht_night 0
scoreboard players set after ht_night 0
scoreboard players set brace ht_night 0
scoreboard players set rush ht_night 0
scoreboard players set rushes ht_night 0
scoreboard players set sea ht_night 0
scoreboard players set ring ht_night 0
scoreboard players set wave ht_night 0
scoreboard players set gait ht_night 0
scoreboard players set settled ht_night 0
scoreboard players set far ht_night 0
scoreboard players set beam ht_night 0
scoreboard players set still ht_night 0
scoreboard players set at-x ht_night 0
scoreboard players set at-z ht_night 0
scoreboard players set mild ht_night 1
execute store result score guests ht_night if entity @a[gamemode=!spectator]
execute unless score met ht_night matches 1 run function {{own:night/guest/nobody_lost}}
execute if score met ht_night matches 1 run scoreboard players set guests ht_night 0
scoreboard players set met ht_night 1
scoreboard players set ashore ht_night 1
# Whoever it comes up beside has as long as after a bite before it begins to mean anything.
scoreboard players set jaws ht_night -44
function {{own:night/guest/made}}
execute at {{body:wave/guest}} run playsound minecraft:entity.elder_guardian.curse hostile @a ~ ~ ~ 2 0.6
schedule function {{own:night/guest/step}} 2t
