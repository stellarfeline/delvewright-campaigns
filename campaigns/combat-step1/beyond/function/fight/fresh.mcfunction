scoreboard objectives add cs dummy
scoreboard objectives add cs_act dummy
scoreboard objectives add cs_t dummy
scoreboard objectives add cs_chain dummy
scoreboard objectives add cs_kind dummy
scoreboard objectives add cs_open_b dummy
scoreboard objectives add cs_open_r dummy
scoreboard objectives add cs_want dummy
scoreboard objectives add cs_want_t dummy
scoreboard objectives add cs_want_d dummy
scoreboard objectives add cs_safe dummy
scoreboard objectives add cs_hold dummy
scoreboard objectives add cs_steady dummy
scoreboard objectives add cs_landed dummy
scoreboard objectives add cs_wind dummy
scoreboard objectives add cs_stam dummy
scoreboard objectives add cs_idle dummy
scoreboard objectives add cs_dir dummy
scoreboard objectives add cs_down dummy
scoreboard objectives add cs_worn dummy
scoreboard objectives add cs_rf dummy
scoreboard objectives add cs_rb dummy
scoreboard objectives add cs_rl dummy
scoreboard objectives add cs_rr dummy
scoreboard objectives add cs_rf_t dummy
scoreboard objectives add cs_rb_t dummy
scoreboard objectives add cs_rl_t dummy
scoreboard objectives add cs_rr_t dummy
scoreboard objectives add cs_any_t dummy
scoreboard objectives add cs_keys_was dummy
scoreboard objectives add cs_fast dummy
scoreboard objectives add cs_gap dummy
scoreboard objectives add cs_turned dummy
scoreboard objectives add cs_quiet dummy
scoreboard objectives add cs_sneak_t dummy
scoreboard objectives add cs_sneak_used dummy
scoreboard objectives add cs_jump_was dummy
scoreboard objectives add cs_run dummy
scoreboard objectives add cs_runkey dummy
scoreboard objectives add cs_braked dummy
scoreboard objectives add cs_pend dummy
scoreboard objectives add cs_pend_k dummy
scoreboard objectives add cs_frame dummy
scoreboard objectives add cs_frame_shown dummy
scoreboard objectives add cs_mode dummy
scoreboard objectives add cs_mode_shown dummy
scoreboard objectives add cs_sips dummy
scoreboard objectives add cs_sips_t dummy
scoreboard objectives add cs_blow dummy
scoreboard objectives add cs_key dummy
scoreboard objectives add cs_style dummy
scoreboard objectives add cs_weight dummy
scoreboard objectives add cs_far dummy
scoreboard objectives add cs_say dummy
scoreboard objectives add cs_clicks dummy
scoreboard objectives add cs_rolls dummy
scoreboard objectives add cs_dodged dummy
scoreboard objectives add cs_wounds dummy
scoreboard objectives add cs_went dummy
scoreboard objectives add cs_bar dummy
scoreboard objectives add cs_own dummy
scoreboard objectives add cs_lift dummy
gamerule minecraft:locator_bar false
gamerule minecraft:natural_health_regeneration false
scoreboard players set #3600 cs 3600
scoreboard players set #546 cs 546
scoreboard players set #1000 cs 1000
scoreboard players set #10 cs 10
scoreboard players set #-1 cs -1
scoreboard players set #step cs 10000
scoreboard players set #still cs 0
scoreboard players set #pk cs -1
scoreboard players set #pt cs 0
scoreboard players set #dt cs 99
scoreboard players set #dstop cs 0
scoreboard players set #cut_off cs 0
scoreboard players set #landed cs 0
schedule function combat-step1:fight/tick 1t
