# It comes down off its yard, into the arms of whoever let it down.
scoreboard objectives add ht_sail dummy
scoreboard objectives add ht_sail_says dummy
scoreboard objectives add ht_sail_shot minecraft.used:minecraft.crossbow
function {{own:night/sail/away}}
# Nobody is there to take it while a scene holds everybody, or all are dead: it waits for the first who is back, unless the boat has it.
execute unless entity @e[type=minecraft:player,gamemode=adventure,limit=1] unless score {{score:flag/lock-off}} matches 1 run return run schedule function {{own:night/sail/begins}} 5t
execute if score {{score:flag/lock-off}} matches 1 run return 0
scoreboard players set state ht_sail 1
execute positioned {{pos:anchor/sail}} run summon minecraft:block_display ~ ~ ~ {Tags:["ht_sail_part"],teleport_duration:1,block_state:{Name:"minecraft:white_wool"},transformation:{translation:[-0.750f,-0.190f,-0.190f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[1.50f,0.38f,0.38f]}}
execute positioned {{pos:anchor/sail}} run summon minecraft:block_display ~ ~ ~ {Tags:["ht_sail_part"],teleport_duration:1,block_state:{Name:"minecraft:stripped_spruce_log",Properties:{axis:"x"}},transformation:{translation:[-0.950f,0.150f,-0.050f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[1.90f,0.10f,0.10f]}}
execute positioned {{pos:anchor/sail}} run summon minecraft:block_display ~ ~ ~ {Tags:["ht_sail_part"],teleport_duration:1,block_state:{Name:"minecraft:brown_wool"},transformation:{translation:[-0.500f,-0.210f,-0.210f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[0.10f,0.42f,0.42f]}}
execute positioned {{pos:anchor/sail}} run summon minecraft:block_display ~ ~ ~ {Tags:["ht_sail_part"],teleport_duration:1,block_state:{Name:"minecraft:brown_wool"},transformation:{translation:[0.400f,-0.210f,-0.210f],left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],scale:[0.10f,0.42f,0.42f]}}
execute positioned {{pos:anchor/sail}} run summon minecraft:interaction ~ ~ ~ {Tags:["ht_sail_box"],width:0f,height:0f,response:1b}
execute positioned {{pos:anchor/sail}} run summon minecraft:marker ~ ~ ~ {Tags:["ht_sail_good"]}
execute positioned {{pos:anchor/sail}} run summon minecraft:marker ~ ~ ~ {Tags:["ht_sail_last"]}
execute positioned {{pos:anchor/sail}} as @e[type=minecraft:player,gamemode=adventure,sort=nearest,limit=1] run function {{own:night/sail/taken}}
function {{own:night/sail/keeps}}
