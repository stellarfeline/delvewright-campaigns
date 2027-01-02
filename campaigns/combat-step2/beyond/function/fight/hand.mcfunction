scoreboard players operation #mode cs = @s cs_blow
scoreboard players operation #mode cs += #mode cs
scoreboard players operation #mode cs += @s cs_weight
execute if score @s cs_act matches 0 if score @s cs_stam matches ..0 run scoreboard players set #mode cs 1
execute if score @s cs_kind matches 3 run scoreboard players set #mode cs 2
execute if score @s cs_kind matches 1 if score @s cs_own matches 0 run scoreboard players set #mode cs 3
execute unless score #mode cs = @s cs_mode_shown run function combat-step2:fight/hand_mode
execute unless score @s cs_frame = @s cs_frame_shown run function combat-step2:fight/hand_frame
