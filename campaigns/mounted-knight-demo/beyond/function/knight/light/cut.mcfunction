execute if score #from kd matches 1 run return run function {{own:knight/go/backcut}}
execute if score #from kd matches 2 run return run function {{own:knight/go/cut}}
execute if score #side kd matches ..-200 run return run function {{own:knight/go/backcut}}
function {{own:knight/go/cut}}
