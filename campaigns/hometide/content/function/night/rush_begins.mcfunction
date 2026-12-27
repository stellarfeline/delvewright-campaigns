# How many are left, over everybody's screen, until none is.
bossbar add hometide:left ""
bossbar set hometide:left color red
bossbar set hometide:left max 40
scoreboard players set rush ht_night 1
schedule function {{own:night/rush_count}} 10t
