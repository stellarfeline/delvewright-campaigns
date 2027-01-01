scoreboard players add @e[type=minecraft:text_display,tag=cs_number] cs 1
execute as @e[type=minecraft:text_display,tag=cs_number,scores={cs=..8}] at @s run tp @s ~ ~0.06 ~
kill @e[type=minecraft:text_display,tag=cs_number,scores={cs=22..}]
