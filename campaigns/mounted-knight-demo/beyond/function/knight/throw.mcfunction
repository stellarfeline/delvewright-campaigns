execute store result score #give kd run attribute @s minecraft:knockback_resistance get 1000
scoreboard players operation #give kd *= #-1 kd
scoreboard players add #give kd 1000
scoreboard players operation #along kd *= #give kd
scoreboard players operation #up kd *= #give kd
scoreboard players operation #along kd /= #1000 kd
scoreboard players operation #up kd /= #1000 kd
execute at @s run tp @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] ~ ~ ~
execute store result score #o0 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[0] 1000
execute store result score #o1 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[1] 1000
execute store result score #o2 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[2] 1000
execute positioned as @s rotated ~ 0 run tp @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] ^ ^ ^1
execute store result score #w0 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[0] 1000
execute store result score #w1 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[1] 1000
execute store result score #w2 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[2] 1000
scoreboard players operation #w0 kd -= #o0 kd
scoreboard players operation #w1 kd -= #o1 kd
scoreboard players operation #w2 kd -= #o2 kd
scoreboard players operation #w0 kd *= #along kd
scoreboard players operation #w0 kd /= #1000 kd
scoreboard players operation #w2 kd *= #along kd
scoreboard players operation #w2 kd /= #1000 kd
execute if entity @s[nbt={OnGround:1b}] run scoreboard players operation #w0 kd *= #1000 kd
execute if entity @s[nbt={OnGround:1b}] run scoreboard players operation #w0 kd /= #drag kd
execute if entity @s[nbt={OnGround:1b}] run scoreboard players operation #w2 kd *= #1000 kd
execute if entity @s[nbt={OnGround:1b}] run scoreboard players operation #w2 kd /= #drag kd
scoreboard players operation #w1 kd = #up kd
execute at @s run tp @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] ^1 ^ ^
execute store result score #a0 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[0] 1000
execute store result score #a1 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[1] 1000
execute store result score #a2 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[2] 1000
scoreboard players operation #a0 kd -= #o0 kd
scoreboard players operation #a1 kd -= #o1 kd
scoreboard players operation #a2 kd -= #o2 kd
scoreboard players operation #a0 kd *= #w0 kd
scoreboard players operation #a1 kd *= #w1 kd
scoreboard players operation #a2 kd *= #w2 kd
scoreboard players operation #a0 kd += #a1 kd
scoreboard players operation #a0 kd += #a2 kd
scoreboard players operation #a0 kd /= #unit kd
scoreboard players operation #+x kd = #a0 kd
scoreboard players operation #-x kd = #a0 kd
scoreboard players operation #-x kd *= #-1 kd
execute if score #+x kd matches ..0 run scoreboard players set #+x kd 0
execute if score #-x kd matches ..0 run scoreboard players set #-x kd 0
execute at @s run tp @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] ^ ^1 ^
execute store result score #a0 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[0] 1000
execute store result score #a1 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[1] 1000
execute store result score #a2 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[2] 1000
scoreboard players operation #a0 kd -= #o0 kd
scoreboard players operation #a1 kd -= #o1 kd
scoreboard players operation #a2 kd -= #o2 kd
scoreboard players operation #a0 kd *= #w0 kd
scoreboard players operation #a1 kd *= #w1 kd
scoreboard players operation #a2 kd *= #w2 kd
scoreboard players operation #a0 kd += #a1 kd
scoreboard players operation #a0 kd += #a2 kd
scoreboard players operation #a0 kd /= #unit kd
scoreboard players operation #+y kd = #a0 kd
scoreboard players operation #-y kd = #a0 kd
scoreboard players operation #-y kd *= #-1 kd
execute if score #+y kd matches ..0 run scoreboard players set #+y kd 0
execute if score #-y kd matches ..0 run scoreboard players set #-y kd 0
execute at @s run tp @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] ^ ^ ^1
execute store result score #a0 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[0] 1000
execute store result score #a1 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[1] 1000
execute store result score #a2 kd run data get entity @e[type=minecraft:marker,tag=kd_push,limit=1,sort=arbitrary] Pos[2] 1000
scoreboard players operation #a0 kd -= #o0 kd
scoreboard players operation #a1 kd -= #o1 kd
scoreboard players operation #a2 kd -= #o2 kd
scoreboard players operation #a0 kd *= #w0 kd
scoreboard players operation #a1 kd *= #w1 kd
scoreboard players operation #a2 kd *= #w2 kd
scoreboard players operation #a0 kd += #a1 kd
scoreboard players operation #a0 kd += #a2 kd
scoreboard players operation #a0 kd /= #unit kd
scoreboard players operation #+z kd = #a0 kd
scoreboard players operation #-z kd = #a0 kd
scoreboard players operation #-z kd *= #-1 kd
execute if score #+z kd matches ..0 run scoreboard players set #+z kd 0
execute if score #-z kd matches ..0 run scoreboard players set #-z kd 0
item replace entity @s saddle with minecraft:stick[minecraft:equippable={slot:"saddle",equip_sound:"minecraft:intentionally_empty"},minecraft:enchantments={"minecraft:vanishing_curse":1}]
item modify entity @s saddle {"function":"minecraft:set_enchantments","enchantments":{"{{own:knight/left}}":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#+x"},"score":"kd"},"{{own:knight/right}}":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#-x"},"score":"kd"},"{{own:knight/up}}":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#+y"},"score":"kd"},"{{own:knight/down}}":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#-y"},"score":"kd"},"{{own:knight/ahead}}":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#+z"},"score":"kd"},"{{own:knight/back}}":{"type":"minecraft:score","target":{"type":"minecraft:fixed","name":"#-z"},"score":"kd"}}}
scoreboard players set @s kd_thrown 2
