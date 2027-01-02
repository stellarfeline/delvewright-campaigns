execute at @s run tp @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] ~ ~ ~
execute store result score #o0 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[0] 1000
execute store result score #o1 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[1] 1000
execute store result score #o2 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[2] 1000
execute positioned as @s rotated ~ 0 run tp @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] ^ ^ ^1
execute store result score #w0 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[0] 1000
execute store result score #w1 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[1] 1000
execute store result score #w2 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[2] 1000
scoreboard players operation #w0 cs -= #o0 cs
scoreboard players operation #w1 cs -= #o1 cs
scoreboard players operation #w2 cs -= #o2 cs
scoreboard players operation #w0 cs *= #along cs
scoreboard players operation #w0 cs /= #1000 cs
scoreboard players operation #w2 cs *= #along cs
scoreboard players operation #w2 cs /= #1000 cs
scoreboard players operation #w0 cs *= #1000 cs
scoreboard players set #drag cs 910
execute if predicate combat-step2:fight/on_ground run scoreboard players set #drag cs 546
scoreboard players operation #w0 cs /= #drag cs
scoreboard players operation #w2 cs *= #1000 cs
scoreboard players set #drag cs 910
execute if predicate combat-step2:fight/on_ground run scoreboard players set #drag cs 546
scoreboard players operation #w2 cs /= #drag cs
scoreboard players operation #w1 cs = #up cs
scoreboard players add #w1 cs 80
execute if predicate combat-step2:fight/on_ground run scoreboard players add #w1 cs 78
execute at @s run tp @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] ^1 ^ ^
execute store result score #a0 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[0] 1000
execute store result score #a1 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[1] 1000
execute store result score #a2 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[2] 1000
scoreboard players operation #a0 cs -= #o0 cs
scoreboard players operation #a1 cs -= #o1 cs
scoreboard players operation #a2 cs -= #o2 cs
scoreboard players operation #a0 cs *= #w0 cs
scoreboard players operation #a1 cs *= #w1 cs
scoreboard players operation #a2 cs *= #w2 cs
scoreboard players operation #a0 cs += #a1 cs
scoreboard players operation #a0 cs += #a2 cs
scoreboard players operation #a0 cs /= #step cs
scoreboard players operation #+x cs = #a0 cs
scoreboard players operation #-x cs = #a0 cs
scoreboard players operation #-x cs *= #-1 cs
execute if score #+x cs matches ..0 run scoreboard players set #+x cs 0
execute if score #-x cs matches ..0 run scoreboard players set #-x cs 0
execute at @s run tp @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] ^ ^1 ^
execute store result score #a0 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[0] 1000
execute store result score #a1 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[1] 1000
execute store result score #a2 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[2] 1000
scoreboard players operation #a0 cs -= #o0 cs
scoreboard players operation #a1 cs -= #o1 cs
scoreboard players operation #a2 cs -= #o2 cs
scoreboard players operation #a0 cs *= #w0 cs
scoreboard players operation #a1 cs *= #w1 cs
scoreboard players operation #a2 cs *= #w2 cs
scoreboard players operation #a0 cs += #a1 cs
scoreboard players operation #a0 cs += #a2 cs
scoreboard players operation #a0 cs /= #step cs
scoreboard players operation #+y cs = #a0 cs
scoreboard players operation #-y cs = #a0 cs
scoreboard players operation #-y cs *= #-1 cs
execute if score #+y cs matches ..0 run scoreboard players set #+y cs 0
execute if score #-y cs matches ..0 run scoreboard players set #-y cs 0
execute at @s run tp @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] ^ ^ ^1
execute store result score #a0 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[0] 1000
execute store result score #a1 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[1] 1000
execute store result score #a2 cs run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[2] 1000
scoreboard players operation #a0 cs -= #o0 cs
scoreboard players operation #a1 cs -= #o1 cs
scoreboard players operation #a2 cs -= #o2 cs
scoreboard players operation #a0 cs *= #w0 cs
scoreboard players operation #a1 cs *= #w1 cs
scoreboard players operation #a2 cs *= #w2 cs
scoreboard players operation #a0 cs += #a1 cs
scoreboard players operation #a0 cs += #a2 cs
scoreboard players operation #a0 cs /= #step cs
scoreboard players operation #+z cs = #a0 cs
scoreboard players operation #-z cs = #a0 cs
scoreboard players operation #-z cs *= #-1 cs
execute if score #+z cs matches ..0 run scoreboard players set #+z cs 0
execute if score #-z cs matches ..0 run scoreboard players set #-z cs 0
item replace entity @s saddle with minecraft:stick[minecraft:equippable={slot:"saddle",equip_sound:"minecraft:intentionally_empty"},minecraft:enchantments={"minecraft:vanishing_curse":1}]
item modify entity @s saddle {"function":"minecraft:set_enchantments","enchantments":{"combat-step2:fight/left":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#+x"},"score":"cs"},"combat-step2:fight/right":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#-x"},"score":"cs"},"combat-step2:fight/up":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#+y"},"score":"cs"},"combat-step2:fight/down":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#-y"},"score":"cs"},"combat-step2:fight/ahead":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#+z"},"score":"cs"},"combat-step2:fight/back":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#-z"},"score":"cs"}}}
scoreboard players set @s cs_worn 2
