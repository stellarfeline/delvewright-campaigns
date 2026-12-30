function {{own:night/guest/light_4}}
execute if score in-lamp-4 ht_night matches 1 as {{body:wave/guest}} at @s run function {{own:night/guest/burnt}}
