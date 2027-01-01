scoreboard players set @a[tag=cs_me] cs_landed 1
scoreboard players set @a[tag=cs_me] cs_hold 2
execute if entity @s[tag=cs_post_body] run return run function combat-step1:fight/clang
scoreboard players set #stop cs 2
scoreboard players set #from_right cs 0
execute store result score #before cs run data get entity @s Health 10
damage @s 7 combat-step1:blow by @a[tag=cs_me,limit=1]
execute store result score #after cs run data get entity @s Health 10
scoreboard players operation #before cs -= #after cs
scoreboard players operation #before cs /= #10 cs
scoreboard players operation #last_wound cs = #before cs
scoreboard players add #landed cs 1
data modify entity @s Health set value 1000f
function combat-step1:fight/recoil
