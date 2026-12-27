# The night's clock, every ten ticks: `beat` turns over, for what is done again and again.
scoreboard objectives add ht_night dummy
execute store success score beat ht_night unless score beat ht_night matches 1
schedule function {{own:night/clock}} 10t
