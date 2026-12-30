# While it stands and waits.
scoreboard players set woken ht_night 0
execute unless score {{score:state/guest}} matches 1 run return run function {{own:night/guest/unmoored}}
schedule function {{own:night/guest/waits}} 2t
execute positioned {{pos:anchor/guest-stand}} unless entity @a[distance=..72] run return run scoreboard players set by ht_night 0
scoreboard players add by ht_night 1
execute if score by ht_night matches 21.. run scoreboard players set by ht_night 11
execute store result score moored ht_night if entity @e[type=minecraft:bat,tag=ht_moored,limit=56]
execute if score by ht_night matches 10 unless score moored ht_night matches 28 run function {{own:night/guest/moored}}
scoreboard players set @a ht_blow 0
scoreboard players set hurt ht_night 0
execute as @e[type=minecraft:bat,tag=ht_moored,limit=56] run function {{own:night/guest/feels}}
# Half of what they have is gone: they are made whole, which moves that time as well.
execute if score hurt ht_night matches 1 as @e[type=minecraft:bat,tag=ht_moored,limit=56] run data modify entity @s Health set value 1024f
execute if score hurt ht_night matches 1 as @e[type=minecraft:bat,tag=ht_moored,limit=56] store result score @s ht_by run data get entity @s HurtByTimestamp
execute if score hurt ht_night matches 1 run scoreboard players set @e[type=minecraft:bat,tag=ht_moored,limit=56] ht_had 2048
execute if entity @a[scores={ht_blow=1..}] run scoreboard players set woken ht_night 1
