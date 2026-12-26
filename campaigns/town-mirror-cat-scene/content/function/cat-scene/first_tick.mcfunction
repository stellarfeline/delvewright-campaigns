# first: one tick of it. Written by design/generator/stagecraft.py.
scoreboard players add first_t mcs 1
execute if score first_t mcs matches 0 run function {{own:cat-scene/dress}}
execute if score first_t mcs matches 0 run execute as @a positioned {{pos:anchor/base}} anchored eyes run rotate @s facing ~13.5 ~5 ~
execute if score first_t mcs matches 99 run data modify entity @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] pose set value "crouching"
execute if score first_t mcs matches 111 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.83 0 24
execute if score first_t mcs matches 111 run execute at @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.3
execute if score first_t mcs matches 112 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.76 0 24
execute if score first_t mcs matches 113 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.72 0 24
execute if score first_t mcs matches 114 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.78 0 24
execute if score first_t mcs matches 115 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.84 0 24
execute if score first_t mcs matches 116 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.88 0 24
execute if score first_t mcs matches 127 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.83 0 24
execute if score first_t mcs matches 127 run execute at @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.2
execute if score first_t mcs matches 128 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.76 0 24
execute if score first_t mcs matches 129 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.72 0 24
execute if score first_t mcs matches 130 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.78 0 24
execute if score first_t mcs matches 131 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.84 0 24
execute if score first_t mcs matches 132 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.88 0 24
execute if score first_t mcs matches 141 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.83 0 24
execute if score first_t mcs matches 141 run execute at @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] run playsound minecraft:item.armor.equip_leather neutral @a ~ ~ ~ 1.2 1.1
execute if score first_t mcs matches 142 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.76 0 24
execute if score first_t mcs matches 143 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.72 0 24
execute if score first_t mcs matches 144 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.78 0 24
execute if score first_t mcs matches 145 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.84 0 24
execute if score first_t mcs matches 146 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-1.88 0 24
execute if score first_t mcs matches 155 run data modify entity @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] pose set value "standing"
execute if score first_t mcs matches 156 run execute positioned {{pos:anchor/base}} run tp @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] ~-1 ~-1 ~-2.1 0 0
execute if score first_t mcs matches 168 run rotate @e[type=minecraft:mannequin,tag=mcs_bernt,limit=1] -80.4 -21.7
execute if score first_t mcs matches 168 run rotate @e[type=minecraft:mannequin,tag=mcs_elin,limit=1] -76.4 -29.3
execute if score first_t mcs matches 168 run rotate @e[type=minecraft:mannequin,tag=mcs_kettil,limit=1] -71.9 -36.6
execute if score first_t mcs matches 168 run rotate @e[type=minecraft:mannequin,tag=mcs_magnhild,limit=1] -63.2 -47.2
execute if score first_t mcs matches 168 run rotate @e[type=minecraft:mannequin,tag=mcs_oskar,limit=1] -42.0 -60.7
execute if score first_t mcs matches 168 run rotate @e[type=minecraft:mannequin,tag=mcs_runa,limit=1] -98.1 -18.7
execute if score first_t mcs matches 168 run rotate @e[type=minecraft:mannequin,tag=mcs_vidar,limit=1] -99.6 -21.7
execute if score first_t mcs matches 168 run rotate @e[type=minecraft:mannequin,tag=mcs_inga,limit=1] -138.0 -60.7
execute if score first_t mcs matches 168 run rotate @e[type=minecraft:mannequin,tag=mcs_agathe,limit=1] facing {{pos:anchor/guest}}
execute if score first_t mcs matches ..330 run schedule function {{own:cat-scene/first_tick}} 1t
