function combat-step1:fight/drop
scoreboard players set @s cs_own 0
scoreboard players set @s cs_act 8
scoreboard players set @s cs_t 0
scoreboard players set @s cs_hold 0
scoreboard players set @s cs_open_b 0
scoreboard players set @s cs_open_r 0
scoreboard players set @s cs_landed 0
scoreboard players set @s cs_want 0
scoreboard players set @s cs_kind 1
scoreboard players set @s cs_chain 2
scoreboard players set @s cs_wind 0
scoreboard players remove @s cs_stam 16
execute if score @s cs_stam matches ..0 run scoreboard players set @s cs_stam 0
scoreboard players set @s cs_idle 0
scoreboard players set @s cs_wind 0
execute at @s run playsound minecraft:entity.player.attack.sweep player @a ~ ~1 ~ 0.8 1.2
execute at @s run function combat-step1:fight/arc/blow_second_b_light
function combat-step1:fight/strike/blow_second_b_light
scoreboard players set @s cs_frame 34
