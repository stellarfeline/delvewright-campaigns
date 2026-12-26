# morning: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add morning_t mcs 1
execute if score morning_t mcs matches 0 run function {{own:strike}}
execute if score morning_t mcs matches 0 run function {{own:cat_home}}
execute if score morning_t mcs matches 0 run execute as @a at @s run rotate @s facing {{pos:anchor/breakfast}}
execute if score morning_t mcs matches ..200 run schedule function {{own:morning_tick}} 1t
