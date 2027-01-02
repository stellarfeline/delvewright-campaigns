execute store result score #r kd run random value 1..100
execute if score #r kd matches ..52 run return run function {{own:knight/light/first_foot_cut}}
execute if score #r kd matches ..64 run return run function {{own:knight/light/first_foot_whirl}}
execute if score #r kd matches ..84 run return run function {{own:knight/go/chain}}
execute if score #r kd matches ..100 run return run function {{own:knight/go/heavy}}
