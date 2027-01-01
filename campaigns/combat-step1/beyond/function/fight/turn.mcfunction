scoreboard players add @s cs_act 0
scoreboard players add @s cs_t 0
scoreboard players add @s cs_chain 0
scoreboard players add @s cs_kind 0
scoreboard players add @s cs_open_b 0
scoreboard players add @s cs_open_r 0
scoreboard players add @s cs_want 0
scoreboard players add @s cs_want_t 0
scoreboard players add @s cs_want_d 0
scoreboard players add @s cs_safe 0
scoreboard players add @s cs_hold 0
scoreboard players add @s cs_steady 0
scoreboard players add @s cs_landed 0
scoreboard players add @s cs_wind 0
scoreboard players add @s cs_stam 0
scoreboard players add @s cs_idle 0
scoreboard players add @s cs_dir 0
scoreboard players add @s cs_dir_was 0
scoreboard players add @s cs_down 0
scoreboard players add @s cs_tap_d 0
scoreboard players add @s cs_tap_t 0
scoreboard players add @s cs_worn 0
scoreboard players add @s cs_pend 0
scoreboard players add @s cs_pend_k 0
scoreboard players add @s cs_frame 0
scoreboard players add @s cs_frame_shown 0
scoreboard players add @s cs_mode 0
scoreboard players add @s cs_mode_shown 0
scoreboard players add @s cs_sips 0
scoreboard players add @s cs_sips_t 0
scoreboard players add @s cs_blow 0
scoreboard players add @s cs_key 0
scoreboard players add @s cs_style 0
scoreboard players add @s cs_weight 0
scoreboard players add @s cs_far 0
scoreboard players add @s cs_say 0
scoreboard players add @s cs_clicks 0
scoreboard players add @s cs_rolls 0
scoreboard players add @s cs_dodged 0
scoreboard players add @s cs_wounds 0
scoreboard players add @s cs_went 0
scoreboard players add @s cs_bar 0
scoreboard players add @s cs_own 0
scoreboard players add @s cs_lift 0
execute unless entity @s[tag=cs_met] run function combat-step1:fight/met
execute unless entity @s[tag=cs_live] run return run function combat-step1:fight/fallen
execute unless items entity @s hotbar.0 *[minecraft:custom_data~{cs_sword:1b}] run function combat-step1:fight/outfit
scoreboard players remove @s[scores={cs_worn=1..}] cs_worn 1
execute if score @s cs_worn matches 1 run item replace entity @s saddle with minecraft:air
execute if score @s cs_steady matches 1.. run scoreboard players remove @s cs_steady 1
function combat-step1:fight/keys
execute if score @s cs_pend matches 1.. run function combat-step1:fight/pending
execute if score @s cs_act matches 1.. run function combat-step1:fight/advance
execute if score @s cs_want matches 1.. run function combat-step1:fight/intent
execute if score @s cs_act matches 1.. if score @s cs_t matches 0 if score @s cs_hold matches 0 run function combat-step1:fight/advance
scoreboard players remove @s cs_want_t 1
execute if score @s cs_want_t matches ..0 run scoreboard players set @s cs_want 0
scoreboard players add @s cs_idle 1
execute if score @s cs_idle matches 16.. if score @s cs_stam matches ..99 run scoreboard players add @s cs_stam 3
execute if score @s cs_stam matches 100.. run scoreboard players set @s cs_stam 100
function combat-step1:fight/bar
function combat-step1:fight/hand
function combat-step1:fight/sips
scoreboard players set #lift cs 0
execute if score @s cs_key matches 0 if score @s cs_style matches 2 if score @s cs_open_r matches 1 if score @s cs_stam matches 1.. run scoreboard players set #lift cs 1
execute if predicate combat-step1:fight/jump run scoreboard players set #lift cs 0
execute if score @s cs_key matches 0 unless score #lift cs = @s cs_lift run function combat-step1:fight/lift
scoreboard players operation @s cs_lift = #lift cs
scoreboard players remove @s cs_say 1
execute if score @s cs_say matches ..0 run function combat-step1:fight/status
