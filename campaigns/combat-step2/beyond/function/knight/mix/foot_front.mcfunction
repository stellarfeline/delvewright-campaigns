execute store result score #r kd run random value 1..100
execute if score #r kd matches ..50 run return run function {{own:knight/light/first_foot_cut}}
execute if score #r kd matches ..80 run return run function {{own:knight/light/first_foot_bash}}
execute if score #r kd matches ..90 run return run function {{own:knight/go/chain}}
execute if score #r kd matches ..100 run return run function {{own:knight/go/heavy}}
