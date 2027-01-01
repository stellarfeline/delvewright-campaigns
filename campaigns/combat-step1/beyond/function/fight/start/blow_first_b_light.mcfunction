function combat-step1:fight/drop
scoreboard players set @s cs_own 0
execute if score #direct cs matches 1 if score @s cs_chain matches 0 run scoreboard players set @s cs_own 1
scoreboard players set @s cs_act 7
scoreboard players set @s cs_t 0
scoreboard players set @s cs_hold 0
scoreboard players set @s cs_open_b 0
scoreboard players set @s cs_open_r 0
scoreboard players set @s cs_landed 0
scoreboard players set @s cs_want 0
scoreboard players set @s cs_kind 1
scoreboard players set @s cs_chain 1
scoreboard players set @s cs_wind 0
scoreboard players remove @s cs_stam 18
execute if score @s cs_stam matches ..0 run scoreboard players set @s cs_stam 0
scoreboard players set @s cs_idle 0
scoreboard players set @s cs_wind 0
execute at @s run playsound minecraft:entity.player.attack.sweep player @a ~ ~1 ~ 0.8 1.05
execute at @s run function combat-step1:fight/arc/blow_first_b_light
function combat-step1:fight/strike/blow_first_b_light
execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 5
execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 91
