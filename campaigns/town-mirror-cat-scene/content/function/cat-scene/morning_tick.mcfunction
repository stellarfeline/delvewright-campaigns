# morning: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add morning_t mcs 1
execute if score morning_t mcs matches 0 run function {{own:cat-scene/strike}}
execute if score morning_t mcs matches 0 run function {{own:cat-scene/cat_home}}
execute if score morning_t mcs matches 0 run execute as @a positioned {{pos:anchor/base}} anchored eyes run rotate @s facing ~-5.9 ~0.2 ~-0.9
execute if score morning_t mcs matches ..300 run schedule function {{own:cat-scene/morning_tick}} 1t
