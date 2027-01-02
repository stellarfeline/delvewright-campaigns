function combat-step2:fight/drop
scoreboard players set @s cs_own 0
scoreboard players set @s cs_act 5
scoreboard players set @s cs_t 0
scoreboard players set @s cs_hold 0
scoreboard players set @s cs_open_b 0
scoreboard players set @s cs_open_r 0
scoreboard players set @s cs_landed 0
scoreboard players set @s cs_want 0
scoreboard players set @s cs_kind 2
scoreboard players set @s cs_chain 0
scoreboard players set @s cs_wind 0
scoreboard players remove @s cs_stam 12
execute if score @s cs_stam matches ..0 run scoreboard players set @s cs_stam 0
scoreboard players set @s cs_idle 0
execute if score @s cs_stam matches 0 run scoreboard players set @s cs_idle -24
execute at @s run playsound minecraft:entity.goat.step player @a ~ ~1 ~ 0.5 1.5
function combat-step2:fight/sip_stopped
function combat-step2:fight/shield_down
scoreboard players set @s cs_frame 103
