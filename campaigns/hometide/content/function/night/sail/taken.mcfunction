# As whoever takes it up.
execute if items entity @s container.* minecraft:crossbow[!minecraft:charged_projectiles=[]] run return run function {{own:night/sail/refused}}
execute if items entity @s weapon.offhand minecraft:crossbow[!minecraft:charged_projectiles=[]] run return run function {{own:night/sail/refused}}
scoreboard players add gen ht_sail 1
scoreboard players operation @s ht_sail = gen ht_sail
scoreboard players set state ht_sail 1
scoreboard players set bends ht_sail -1000
scoreboard players set @s ht_sail_shot 0
data modify entity @e[type=minecraft:interaction,tag=ht_sail_box,limit=1] width set value 0f
data modify entity @e[type=minecraft:interaction,tag=ht_sail_box,limit=1] height set value 0f
execute as @e[type=minecraft:block_display,tag=ht_sail_part,limit=8] run data modify entity @s Glowing set value 0b
scoreboard players set @s ht_sail_says 1
scoreboard players set says ht_sail 100
execute at @s run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 0.7
schedule function {{own:night/sail/hush}} 10t
