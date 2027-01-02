function combat-step2:fight/drop
scoreboard players set @s cs_own 0
execute if score #direct cs matches 1 if score @s cs_chain matches 0 run scoreboard players set @s cs_own 1
scoreboard players set @s cs_act 1
scoreboard players set @s cs_t 0
scoreboard players set @s cs_hold 0
scoreboard players set @s cs_open_b 0
scoreboard players set @s cs_open_r 0
scoreboard players set @s cs_landed 0
scoreboard players set @s cs_want 0
scoreboard players set @s cs_kind 1
scoreboard players set @s cs_chain 1
scoreboard players set @s cs_wind 1
scoreboard players remove @s cs_stam 18
execute if score @s cs_stam matches ..0 run scoreboard players set @s cs_stam 0
scoreboard players set @s cs_idle 0
execute if score @s cs_stam matches 0 run scoreboard players set @s cs_idle -24
function combat-step2:fight/shield_down
execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 1
execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 14
