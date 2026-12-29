execute positioned ^-1.615 ^ ^ run function {{own:night/guest/mark_at}}
execute positioned ^1.615 ^ ^ run function {{own:night/guest/mark_at}}
scoreboard players remove line ht_night 1
execute if score line ht_night matches 1.. positioned ^ ^ ^1.1 run function {{own:night/guest/line}}
