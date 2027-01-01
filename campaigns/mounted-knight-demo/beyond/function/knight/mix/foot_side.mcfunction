execute store result score #r kd run random value 1..100
execute if score #r kd matches ..46 run return run function {{own:knight/light/first_foot_cut}}
execute if score #r kd matches ..100 run return run function {{own:knight/light/first_foot_whirl}}
