scoreboard players set @s cs_pend 0
scoreboard players add @s cs_dodged 1
execute at @s run playsound minecraft:block.amethyst_block.chime player @a ~ ~1 ~ 1.6 1.3
execute at @s run playsound minecraft:entity.player.attack.nodamage player @a ~ ~1 ~ 1 0.7
execute at @s run particle minecraft:end_rod ~ ~0.9 ~ 0.4 0.4 0.4 0.06 10
title @s times 0 8 5
title @s subtitle {"text": "闪过  dodged", "color": "aqua"}
title @s title ""
