execute store result score #r kd run random value 1..100
execute if score #r kd matches ..50 run return run function {{own:knight/light/first_cut}}
execute if score #r kd matches ..70 run return run function {{own:knight/go/sweep}}
execute if score #r kd matches ..86 run return run function {{own:knight/go/cleave}}
execute if score #r kd matches ..100 run return run function {{own:knight/pick_rear}}
