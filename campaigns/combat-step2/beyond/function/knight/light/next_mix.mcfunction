execute store result score #r kd run random value 1..100
execute if score #r kd matches ..66 run return run function {{own:knight/light/cut}}
execute if score #r kd matches ..100 run return run function {{own:knight/light/next_side}}
