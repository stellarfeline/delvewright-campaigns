execute store result score #ground cs if predicate combat-step1:fight/on_ground
function combat-step1:fight/fast
execute if score #rf cs matches 1 if score @s cs_rf matches 0 run function combat-step1:fight/tap_rf
execute if score #rb cs matches 1 if score @s cs_rb matches 0 run function combat-step1:fight/tap_rb
execute if score #rl cs matches 1 if score @s cs_rl matches 0 run function combat-step1:fight/tap_rl
execute if score #rr cs matches 1 if score @s cs_rr matches 0 run function combat-step1:fight/tap_rr
scoreboard players operation #faster cs = #v cs
scoreboard players operation #faster cs -= @s cs_fast
execute if score @s cs_act matches 0 if score @s cs_worn matches 0 if score #ground cs matches 1 if score #keys cs matches 0 if score @s cs_keys_was matches 0 if score #faster cs matches 2.. run function combat-step1:fight/unseen
scoreboard players operation #hold cs = @s cs_fast
scoreboard players operation #hold cs *= #546 cs
scoreboard players operation #hold cs /= #1000 cs
scoreboard players add #hold cs 18
execute if score @s cs_gap matches 1 unless score #v cs = @s cs_fast run function combat-step1:fight/gap_sure
execute if score @s cs_act matches 0 if score @s cs_worn matches 0 if score #ground cs matches 1 if score @s cs_turned matches 0 if score #keys cs matches 1.. if score #keys cs = @s cs_keys_was unless score #v cs = @s cs_fast if score #v cs matches 15.. if score #v cs < #hold cs run scoreboard players set @s cs_gap 1
execute if score #run cs matches 1 if score @s cs_run matches 0 if score #runkey cs matches 0 if score @s cs_runkey matches 0 run function combat-step1:fight/tapped_rf
scoreboard players operation @s cs_fast = #v cs
