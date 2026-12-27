scoreboard objectives add ht_night dummy
scoreboard players set down ht_night 0
scoreboard players set lying ht_night 1
schedule function {{own:night/guest/breathes}} 20t
