# The slice's one clock, every ten ticks: it turns the lamplight's beat over and
# counts the run's half seconds while the run is timed.
scoreboard objectives add tms.clock dummy
execute store success score second tms.clock unless score second tms.clock matches 1
execute if score timed tms.clock matches 1 run scoreboard players add halves tms.clock 1
schedule function {{own:clock}} 10t
