# Whoever clicks the cat, the party has clicked her: once in a while, not once a tick.
scoreboard players add clicks mcs 0
scoreboard players remove rest mcs 1
scoreboard players remove purr mcs 1
execute if score clicks mcs matches ..1 if score purr mcs matches ..0 at @e[type=minecraft:cat,tag=mcs_cat,limit=1] run playsound minecraft:entity.cat.purr neutral @a ~ ~ ~ 0.8 0.9
execute if score purr mcs matches ..0 run scoreboard players set purr mcs 46
execute as @e[type=minecraft:interaction,tag=mcs_click1] if data entity @s interaction run function {{own:cat-scene/clicked}}
execute as @e[type=minecraft:interaction,tag=mcs_click1] if data entity @s attack run function {{own:cat-scene/clicked}}
execute as @e[type=minecraft:interaction,tag=mcs_click2] if data entity @s interaction run function {{own:cat-scene/clicked}}
execute as @e[type=minecraft:interaction,tag=mcs_click2] if data entity @s attack run function {{own:cat-scene/clicked}}
execute as @e[type=minecraft:interaction,tag=mcs_click3] if data entity @s interaction run function {{own:cat-scene/clicked}}
execute as @e[type=minecraft:interaction,tag=mcs_click3] if data entity @s attack run function {{own:cat-scene/clicked}}
execute as @e[type=minecraft:interaction,tag=mcs_click4] if data entity @s interaction run function {{own:cat-scene/clicked}}
execute as @e[type=minecraft:interaction,tag=mcs_click4] if data entity @s attack run function {{own:cat-scene/clicked}}
execute as @e[type=minecraft:interaction,tag=mcs_click1] if data entity @s interaction run data remove entity @s interaction
execute as @e[type=minecraft:interaction,tag=mcs_click1] if data entity @s attack run data remove entity @s attack
execute as @e[type=minecraft:interaction,tag=mcs_click2] if data entity @s interaction run data remove entity @s interaction
execute as @e[type=minecraft:interaction,tag=mcs_click2] if data entity @s attack run data remove entity @s attack
execute as @e[type=minecraft:interaction,tag=mcs_click3] if data entity @s interaction run data remove entity @s interaction
execute as @e[type=minecraft:interaction,tag=mcs_click3] if data entity @s attack run data remove entity @s attack
execute as @e[type=minecraft:interaction,tag=mcs_click4] if data entity @s interaction run data remove entity @s interaction
execute as @e[type=minecraft:interaction,tag=mcs_click4] if data entity @s attack run data remove entity @s attack
execute if entity @e[type=minecraft:interaction,tag=mcs_click] run schedule function {{own:cat-scene/listen}} 1t
