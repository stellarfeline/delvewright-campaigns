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
scoreboard players add @s cs_down 0
scoreboard players add @s cs_worn 0
scoreboard players add @s cs_rf 0
scoreboard players add @s cs_rb 0
scoreboard players add @s cs_rl 0
scoreboard players add @s cs_rr 0
scoreboard players add @s cs_rf_t 0
scoreboard players add @s cs_rb_t 0
scoreboard players add @s cs_rl_t 0
scoreboard players add @s cs_rr_t 0
scoreboard players add @s cs_any_t 0
scoreboard players add @s cs_keys_was 0
scoreboard players add @s cs_fast 0
scoreboard players add @s cs_gap 0
scoreboard players add @s cs_turned 0
scoreboard players add @s cs_quiet 0
scoreboard players add @s cs_sneak_t 0
scoreboard players add @s cs_sneak_used 0
scoreboard players add @s cs_jump_was 0
scoreboard players add @s cs_run 0
scoreboard players add @s cs_runkey 0
scoreboard players add @s cs_braked 0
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
scoreboard players add @s cs_guard 0
scoreboard players add @s cs_hard 0
scoreboard players add @s cs_ran 0
execute unless entity @s[tag=cs_met] run function combat-step2:fight/met
execute unless entity @s[tag=cs_live] run return run function combat-step2:fight/fallen
execute if score @s cs_mode matches 1 run return run function combat-step2:fight/plain
execute unless items entity @s hotbar.0 *[minecraft:custom_data~{cs_sword:1b}] run function combat-step2:fight/outfit
scoreboard players remove @s[scores={cs_worn=1..}] cs_worn 1
execute if score @s cs_worn matches 1 run item replace entity @s saddle with minecraft:air
execute if score @s cs_steady matches 1.. run scoreboard players remove @s cs_steady 1
function combat-step2:fight/keys
execute if score @s cs_chain matches 1..2 if score @s cs_t matches ..2 if score #runkey cs matches 1 if score #runkey_was cs matches 0 run function combat-step2:fight/late_big
execute if score @s cs_pend matches 1.. run function combat-step2:fight/pending
execute if score @s cs_act matches 1.. run function combat-step2:fight/advance
execute if score @s cs_want matches 1.. run function combat-step2:fight/intent
execute if score @s cs_act matches 1.. if score @s cs_t matches 0 if score @s cs_hold matches 0 run function combat-step2:fight/advance
scoreboard players remove @s cs_want_t 1
execute if score @s cs_want_t matches ..0 run scoreboard players set @s cs_want 0
scoreboard players add @s cs_idle 1
execute if score @s cs_idle matches 16.. if score @s cs_stam matches ..99 run scoreboard players add @s cs_stam 3
execute if score @s cs_guard matches 1.. if score @s cs_idle matches 16.. if score @s cs_stam matches ..99 run scoreboard players remove @s cs_stam 2
execute if score @s cs_guard matches 1.. run scoreboard players remove @s cs_guard 1
execute if score @s cs_stam matches 100.. run scoreboard players set @s cs_stam 100
function combat-step2:fight/bar
function combat-step2:fight/hand
function combat-step2:fight/sips
scoreboard players set #lift cs 0
execute if score @s cs_key matches 0 if score @s cs_style matches 2 if score @s cs_open_r matches 1 if score @s cs_stam matches 1.. run scoreboard players set #lift cs 1
execute if predicate combat-step2:fight/jump run scoreboard players set #lift cs 0
execute if score @s cs_key matches 0 unless score #lift cs = @s cs_lift run function combat-step2:fight/lift
scoreboard players operation @s cs_lift = #lift cs
scoreboard players remove @s cs_say 1
execute if score @s cs_say matches ..0 run function combat-step2:fight/status
