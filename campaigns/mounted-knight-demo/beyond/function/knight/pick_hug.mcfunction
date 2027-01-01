scoreboard players add #blows kd 1
function {{own:knight/bearing}}
execute if score #drink kd matches 1 run return run function {{own:knight/light/first_cut}}
execute if score #side kd matches -550..550 run return run function {{own:knight/mix/front}}
execute if score #side kd matches 550..1300 run return run function {{own:knight/mix/right}}
execute if score #side kd matches -1300..-550 run return run function {{own:knight/mix/left}}
function {{own:knight/mix/behind}}
