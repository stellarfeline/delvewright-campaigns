# Whoever clicks the cat, the party has clicked her: once in a while, not once a tick.
scoreboard players remove rest mcs 1
scoreboard players remove purr mcs 1
execute if score clicks mcs matches ..1 if score purr mcs matches ..0 at @e[type=minecraft:cat,tag=mcs_cat,limit=1] run playsound minecraft:entity.cat.purr neutral @a ~ ~ ~ 0.8 0.9
execute if score purr mcs matches ..0 run scoreboard players set purr mcs 46
execute as @e[type=minecraft:interaction,tag=mcs_click] if data entity @s interaction run function {{own:clicked}}
execute as @e[type=minecraft:interaction,tag=mcs_click] if data entity @s attack run function {{own:clicked}}
execute if entity @e[type=minecraft:interaction,tag=mcs_click] run schedule function {{own:listen}} 1t
