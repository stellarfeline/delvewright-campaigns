# A press on the grindstone: a blade goes on, or comes off.
scoreboard objectives add ht_day dummy
scoreboard players add blades ht_day 0
scoreboard players add on ht_day 0
scoreboard players add heat ht_day 0
execute if score on ht_day matches 1 run return run function {{own:day/whet/off}}
function {{own:day/whet/on}}
