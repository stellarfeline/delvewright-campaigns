tag @s add cs_swept
execute if score @s cs_safe matches 1 run return run function combat-step1:fight/dodged
execute if score @s cs_far matches 1 run return run function combat-step1:fight/held/overhead
function combat-step1:fight/wound/overhead
