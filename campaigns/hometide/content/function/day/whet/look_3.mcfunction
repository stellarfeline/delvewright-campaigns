execute if entity @e[type=minecraft:item,nbt={Item:{id:"minecraft:copper_sword"}}] run return 0
execute if items entity @a container.* minecraft:copper_sword run return 0
execute if items entity @a weapon.offhand minecraft:copper_sword run return 0
execute if items entity @a player.cursor minecraft:copper_sword run return 0
execute if items entity @a player.crafting.* minecraft:copper_sword run return 0
# It is nowhere: whoever is nearest the stone has it.
execute positioned {{pos:anchor/forge-anvil}} run execute as @a[gamemode=adventure,sort=nearest,limit=1] run function {{own:day/whet/for_3}}
