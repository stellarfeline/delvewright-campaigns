function combat-step2:fight/drop
scoreboard players set @s cs_own 0
scoreboard players set @s cs_act 6
scoreboard players set @s cs_t 0
scoreboard players set @s cs_hold 0
scoreboard players set @s cs_open_b 0
scoreboard players set @s cs_open_r 0
scoreboard players set @s cs_landed 0
scoreboard players set @s cs_want 0
scoreboard players set @s cs_kind 3
scoreboard players set @s cs_chain 0
scoreboard players set @s cs_wind 0
function combat-step2:fight/sip_stopped
scoreboard players set @s cs_frame 105
