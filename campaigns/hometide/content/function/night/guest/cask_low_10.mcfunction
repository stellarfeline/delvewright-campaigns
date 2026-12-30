function {{own:night/guest/row_low_10}}
execute if score in-roll-low-10 ht_night matches 1 as {{body:wave/guest}} at @s run function {{own:night/guest/floored}}
