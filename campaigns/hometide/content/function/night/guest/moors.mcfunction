# It waits in the harbour, and is struck where it is seen there too.
scoreboard objectives add ht_night dummy
scoreboard objectives add ht_blow dummy
scoreboard objectives add ht_struck dummy
scoreboard objectives add ht_by dummy
scoreboard objectives add ht_wall dummy
scoreboard objectives add ht_had dummy
scoreboard players set by ht_night 0
scoreboard players set woken ht_night 0
function {{own:night/guest/unmoored}}
schedule function {{own:night/guest/waits}} 2t
