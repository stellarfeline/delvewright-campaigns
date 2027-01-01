execute store result score #r kd run random value 1..100
execute if score #r kd matches ..48 run return run function {{own:knight/light/first_cut}}
execute if score #r kd matches ..92 run return run function {{own:knight/light/first_shoulder}}
execute if score #r kd matches ..100 run return run function {{own:knight/go/sweep}}
