scoreboard players remove #more kd 1
scoreboard players add #links kd 1
function {{own:knight/bearing}}
execute if score #more kd matches 0 if score #ending kd matches 1 if score #side kd matches -700..700 run return run function {{own:knight/go/heavy}}
function {{own:knight/light/foot_next_mix}}
