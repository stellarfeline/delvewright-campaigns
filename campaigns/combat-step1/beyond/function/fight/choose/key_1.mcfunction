scoreboard players set @s cs_key 1
function combat-step1:fight/settled
execute at @s run playsound minecraft:block.note_block.hat player @s ~ ~1 ~ 1 1.4
execute at @s run playsound minecraft:ui.button.click player @s ~ ~1 ~ 0.5 1.2
execute as @e[type=minecraft:block_display,tag=cs_lamp_key_0] run data modify entity @s block_state.Name set value "minecraft:smooth_stone"
execute as @e[type=minecraft:block_display,tag=cs_lamp_key_1] run data modify entity @s block_state.Name set value "minecraft:verdant_froglight"
execute as @e[type=minecraft:block_display,tag=cs_lamp_key_2] run data modify entity @s block_state.Name set value "minecraft:smooth_stone"
execute as @e[type=minecraft:block_display,tag=cs_lamp_key_3] run data modify entity @s block_state.Name set value "minecraft:smooth_stone"
