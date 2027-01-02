execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tp @e[tag=kd_ghost_horse_0,type=!minecraft:player,limit=1,sort=arbitrary] ^2.8971 ^ ^-2.1246 ~ 0
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tp @e[tag=kd_ghost_horse_1,type=!minecraft:player,limit=1,sort=arbitrary] ^-2.8971 ^ ^-2.1246 ~ 0
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tp @e[tag=kd_ghost_horse_2,type=!minecraft:player,limit=1,sort=arbitrary] ^5.7942 ^ ^-4.2491 ~ 0
execute at @e[type=minecraft:marker,tag=kd_root,limit=1,sort=arbitrary] run tp @e[tag=kd_ghost_horse_3,type=!minecraft:player,limit=1,sort=arbitrary] ^-5.7942 ^ ^-4.2491 ~ 0
execute at @e[tag=kd_ghost_horse_0,type=!minecraft:player,limit=1,sort=arbitrary] run tp @e[tag=kd_ghost_rider_0,type=!minecraft:player,limit=1,sort=arbitrary] ^ ^1.054 ^ ~ 0
execute at @e[tag=kd_ghost_horse_1,type=!minecraft:player,limit=1,sort=arbitrary] run tp @e[tag=kd_ghost_rider_1,type=!minecraft:player,limit=1,sort=arbitrary] ^ ^1.054 ^ ~ 0
execute at @e[tag=kd_ghost_horse_2,type=!minecraft:player,limit=1,sort=arbitrary] run tp @e[tag=kd_ghost_rider_2,type=!minecraft:player,limit=1,sort=arbitrary] ^ ^1.054 ^ ~ 0
execute at @e[tag=kd_ghost_horse_3,type=!minecraft:player,limit=1,sort=arbitrary] run tp @e[tag=kd_ghost_rider_3,type=!minecraft:player,limit=1,sort=arbitrary] ^ ^1.054 ^ ~ 0
execute rotated as @e[tag=kd_ghost_rider_0,type=!minecraft:player,limit=1,sort=arbitrary] run rotate @e[tag=kd_ghost_weapon_0,type=!minecraft:player,limit=1,sort=arbitrary] ~ 0
execute rotated as @e[tag=kd_ghost_rider_1,type=!minecraft:player,limit=1,sort=arbitrary] run rotate @e[tag=kd_ghost_weapon_1,type=!minecraft:player,limit=1,sort=arbitrary] ~ 0
execute rotated as @e[tag=kd_ghost_rider_2,type=!minecraft:player,limit=1,sort=arbitrary] run rotate @e[tag=kd_ghost_weapon_2,type=!minecraft:player,limit=1,sort=arbitrary] ~ 0
execute rotated as @e[tag=kd_ghost_rider_3,type=!minecraft:player,limit=1,sort=arbitrary] run rotate @e[tag=kd_ghost_weapon_3,type=!minecraft:player,limit=1,sort=arbitrary] ~ 0
data modify entity @e[tag=kd_ghost_horse_0,type=!minecraft:player,limit=1,sort=arbitrary] EatingHaystack set value 0b
data modify entity @e[tag=kd_ghost_horse_1,type=!minecraft:player,limit=1,sort=arbitrary] EatingHaystack set value 0b
data modify entity @e[tag=kd_ghost_horse_2,type=!minecraft:player,limit=1,sort=arbitrary] EatingHaystack set value 0b
data modify entity @e[tag=kd_ghost_horse_3,type=!minecraft:player,limit=1,sort=arbitrary] EatingHaystack set value 0b
data modify entity @e[tag=kd_ghost_rider_0,type=!minecraft:player,limit=1,sort=arbitrary] Pose set from entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose
data modify entity @e[tag=kd_ghost_rider_1,type=!minecraft:player,limit=1,sort=arbitrary] Pose set from entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose
data modify entity @e[tag=kd_ghost_rider_2,type=!minecraft:player,limit=1,sort=arbitrary] Pose set from entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose
data modify entity @e[tag=kd_ghost_rider_3,type=!minecraft:player,limit=1,sort=arbitrary] Pose set from entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose
data modify entity @e[tag=kd_ghost_weapon_0,type=!minecraft:player,limit=1,sort=arbitrary] transformation set from entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation
data modify entity @e[tag=kd_ghost_weapon_1,type=!minecraft:player,limit=1,sort=arbitrary] transformation set from entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation
data modify entity @e[tag=kd_ghost_weapon_2,type=!minecraft:player,limit=1,sort=arbitrary] transformation set from entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation
data modify entity @e[tag=kd_ghost_weapon_3,type=!minecraft:player,limit=1,sort=arbitrary] transformation set from entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation
