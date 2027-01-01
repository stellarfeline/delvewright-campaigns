execute if score #from kd matches 1 run return run function {{own:knight/go/foot_backcut}}
execute if score #from kd matches 2 run return run function {{own:knight/go/foot_cut}}
execute if score #side kd matches ..-300 run return run function {{own:knight/go/foot_backcut}}
function {{own:knight/go/foot_cut}}
