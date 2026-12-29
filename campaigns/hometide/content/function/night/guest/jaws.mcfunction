# Two ticks of what it is about to do.
scoreboard players add sea ht_night 2
execute if score hold ht_night matches 1.. if score blow ht_night matches 1 run function {{own:night/guest/mouth_shut}}
execute if score hold ht_night matches 1.. run scoreboard players set brace ht_night 0
execute if score hold ht_night matches 1.. run scoreboard players set blow ht_night 0
# What is left of its rest runs on while it is held: a device never brings a blow nearer.
execute if score hold ht_night matches 1.. unless score jaws ht_night matches ..-1 run return run scoreboard players set jaws ht_night 0
execute if score jaws ht_night matches ..-1 run return run scoreboard players add jaws ht_night 2
execute unless score blow ht_night matches 1.. run function {{own:night/guest/chooses}}
execute unless score blow ht_night matches 1.. run return 0
scoreboard players add jaws ht_night 2
execute if score blow ht_night matches 1 if score jaws ht_night matches 2 run execute at @s run playsound minecraft:entity.ravager.roar hostile @a ~ ~ ~ 1.8 0.5
execute if score blow ht_night matches 1 if score jaws ht_night matches 2 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_1}}
execute if score blow ht_night matches 1 if score jaws ht_night matches 8 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_1}}
execute if score blow ht_night matches 1 if score jaws ht_night matches 14 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_1}}
execute if score blow ht_night matches 1 if score jaws ht_night matches 20 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_1}}
execute if score blow ht_night matches 1 if score jaws ht_night matches 26 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_1}}
execute if score blow ht_night matches 1 if score jaws ht_night matches 28.. rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run return run function {{own:night/guest/strikes_1}}
execute if score blow ht_night matches 2 if score jaws ht_night matches 2 run execute at @s run playsound minecraft:entity.ender_dragon.growl hostile @a ~ ~ ~ 1.8 1.4
execute if score blow ht_night matches 2 if score jaws ht_night matches 2 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_2}}
execute if score blow ht_night matches 2 if score jaws ht_night matches 8 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_2}}
execute if score blow ht_night matches 2 if score jaws ht_night matches 14 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_2}}
execute if score blow ht_night matches 2 if score jaws ht_night matches 20 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_2}}
execute if score blow ht_night matches 2 if score jaws ht_night matches 26 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_2}}
execute if score blow ht_night matches 2 if score jaws ht_night matches 32.. rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run return run function {{own:night/guest/strikes_2}}
execute if score blow ht_night matches 3 if score jaws ht_night matches 2 run execute at @s run playsound minecraft:entity.warden.sonic_charge hostile @a ~ ~ ~ 1.8 0.7
execute if score blow ht_night matches 3 if score jaws ht_night matches 2 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_3}}
execute if score blow ht_night matches 3 if score jaws ht_night matches 8 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_3}}
execute if score blow ht_night matches 3 if score jaws ht_night matches 14 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_3}}
execute if score blow ht_night matches 3 if score jaws ht_night matches 20 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_3}}
execute if score blow ht_night matches 3 if score jaws ht_night matches 26 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_3}}
execute if score blow ht_night matches 3 if score jaws ht_night matches 32 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_3}}
execute if score blow ht_night matches 3 if score jaws ht_night matches 36.. rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run return run function {{own:night/guest/strikes_3}}
execute if score blow ht_night matches 4 if score jaws ht_night matches 2 run execute at @s run playsound minecraft:entity.elder_guardian.ambient hostile @a ~ ~ ~ 1.8 0.6
execute if score blow ht_night matches 4 if score jaws ht_night matches 2 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_4}}
execute if score blow ht_night matches 4 if score jaws ht_night matches 8 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_4}}
execute if score blow ht_night matches 4 if score jaws ht_night matches 14 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_4}}
execute if score blow ht_night matches 4 if score jaws ht_night matches 20 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_4}}
execute if score blow ht_night matches 4 if score jaws ht_night matches 26 rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run function {{own:night/guest/shows_4}}
execute if score blow ht_night matches 4 if score jaws ht_night matches 30.. rotated as @e[type=minecraft:marker,tag=ht_guest_aim,limit=1] run return run function {{own:night/guest/strikes_4}}
