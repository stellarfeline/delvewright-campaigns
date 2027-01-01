execute if score #drink kd matches 1 run return run function {{own:knight/go/sweep}}
scoreboard players add #blows kd 1
execute store result score #r kd run random value 1..100
execute if score #r kd matches ..40 run return run function {{own:knight/go/sweep}}
execute if score #r kd matches ..80 run return run function {{own:knight/go/cleave}}
execute if score #reared kd matches 1 run return run function {{own:knight/go/cleave}}
function {{own:knight/go/rear}}
