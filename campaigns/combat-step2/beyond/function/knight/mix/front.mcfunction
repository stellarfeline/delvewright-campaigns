execute store result score #r kd run random value 1..100
execute if score #r kd matches ..62 run return run function {{own:knight/light/first_cut}}
execute if score #r kd matches ..76 run return run function {{own:knight/pick_rear}}
execute if score #r kd matches ..88 run return run function {{own:knight/go/cleave}}
execute if score #r kd matches ..100 run return run function {{own:knight/go/sweep}}
