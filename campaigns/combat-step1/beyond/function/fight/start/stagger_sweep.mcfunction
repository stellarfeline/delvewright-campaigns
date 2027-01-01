function combat-step1:fight/drop
scoreboard players set @s cs_own 0
scoreboard players set @s cs_act 23
scoreboard players set @s cs_t 0
scoreboard players set @s cs_hold 0
scoreboard players set @s cs_open_b 0
scoreboard players set @s cs_open_r 0
scoreboard players set @s cs_landed 0
scoreboard players set @s cs_want 0
scoreboard players set @s cs_kind 3
scoreboard players set @s cs_chain 0
scoreboard players set @s cs_wind 0
execute at @s run playsound minecraft:entity.player.attack.knockback player @a ~ ~1 ~ 1 0.7
execute at @s run rotate @s ~ ~5
function combat-step1:fight/sip_stopped
attribute @s minecraft:movement_speed modifier remove combat-step1:act
attribute @s minecraft:movement_speed modifier add combat-step1:act -0.65 add_multiplied_total
scoreboard players set @s cs_frame 140
