scoreboard objectives add kd dummy
scoreboard objectives add kd_high dummy
scoreboard objectives add kd_stag dummy
scoreboard objectives add kd_thrown dummy
scoreboard objectives add kd_drink dummy
scoreboard objectives add kd_tired dummy
scoreboard objectives add kd_set dummy
scoreboard objectives add kd_block minecraft.custom:minecraft.damage_blocked_by_shield
scoreboard players set #3600 kd 3600
scoreboard players set #1000 kd 1000
scoreboard players set #-1 kd -1
scoreboard players set #drag kd 546
scoreboard players set #unit kd 20000
scoreboard players add #fresh kd 1
scoreboard players add #lawn kd 0
function {{own:knight/lawn}}
function {{own:knight/camp}}
execute store result score #n kd if entity @e[tag=kd,type=!minecraft:player]
execute unless score #n kd matches 28 run function {{own:knight/make}}
attribute @e[type=minecraft:horse,tag=kd_horse,limit=1,sort=arbitrary] minecraft:scale base set 1.3
attribute @e[type=minecraft:horse,tag=kd_rearer,limit=1,sort=arbitrary] minecraft:scale base set 0.0625
execute positioned {{pos:anchor/node-camp}} run tp @e[type=minecraft:marker,tag=kd_beat,limit=1,sort=arbitrary] ~ ~ ~50 0 0
execute at @e[type=minecraft:marker,tag=kd_beat,limit=1,sort=arbitrary] run tp @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] ~13 ~ ~ 0 0
tp @e[type=minecraft:marker,tag=kd_seen1,limit=1,sort=arbitrary] @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary]
tp @e[type=minecraft:marker,tag=kd_seen2,limit=1,sort=arbitrary] @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary]
tag @a remove kd_hit
tag @a remove kd_prey
tag @a remove kd_live
tag @a remove kd_ghosted
execute positioned {{pos:anchor/node-field}} run tp @e[tag=kd_ghost,type=!minecraft:player] ~ ~-30 ~
function {{own:knight/ghost/gone}}
scoreboard players set #state kd 0
scoreboard players set #t kd 0
scoreboard players set #blows kd 0
scoreboard players set #again kd 0
scoreboard players set #leapt kd 0
scoreboard players set #lost kd 0
scoreboard players set #fell kd 0
scoreboard players set #from kd 0
scoreboard players set #more kd 0
scoreboard players set #links kd 0
scoreboard players set #ending kd 0
scoreboard players set #wait kd 0
scoreboard players set #drink kd 0
scoreboard players set #gone kd 0
scoreboard players set #ghosts kd 0
scoreboard players set #reared kd 0
scoreboard players set #thrown kd 0
scoreboard players set #loose kd 0
scoreboard players set #wound kd 0
scoreboard players set #off kd 0
scoreboard players set #far kd 0
scoreboard players set #bal kd 0
scoreboard players set #tip kd 0
scoreboard players set #sure kd 0
scoreboard players set #bal_t kd 0
function {{own:knight/balance/found}}
scoreboard players set #sure kd 0
scoreboard players set #hp kd 2500
bossbar add combat-step2:knight "马上骑士  The Mounted Knight"
bossbar set combat-step2:knight max 2500
bossbar set combat-step2:knight value 2500
bossbar set combat-step2:knight color red
bossbar set combat-step2:knight visible false
bossbar add combat-step2:balance "架势  Balance"
bossbar set combat-step2:balance max 100
bossbar set combat-step2:balance color yellow
bossbar set combat-step2:balance style notched_10
bossbar set combat-step2:balance visible false
function {{own:knight/place}}
schedule function {{own:knight/tick}} 1t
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
scoreboard objectives add cs_guard dummy
scoreboard objectives add cs_hard dummy
scoreboard objectives add cs_ran dummy
scoreboard objectives add cs_poise dummy
scoreboard objectives add cs_poise_t dummy
scoreboard objectives add cs_tough dummy
scoreboard objectives add cs_set dummy
scoreboard objectives add cs_refill dummy
gamerule minecraft:locator_bar false
gamerule minecraft:natural_health_regeneration false
scoreboard players set #3600 cs 3600
scoreboard players set #546 cs 546
scoreboard players set #1000 cs 1000
scoreboard players set #10 cs 10
scoreboard players set #-1 cs -1
scoreboard players set #step cs 10000
scoreboard players add #struck kd 0
scoreboard players add #tip kd 0
scoreboard players add #open kd 0
scoreboard players add #landed cs 0
scoreboard players add #cut_off cs 0
scoreboard players add #staggers cs 0
scoreboard players set @a cs_refill 1
