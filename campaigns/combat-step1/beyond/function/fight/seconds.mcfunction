function combat-step1:fight/lawn
execute if score #lawn cs matches 1 run function combat-step1:fight/camp
execute store result score #n cs if entity @e[tag=cs,type=!minecraft:player]
execute if score #lawn cs matches 1 unless score #n cs matches 16 run function combat-step1:fight/make
effect give @a[gamemode=adventure] minecraft:saturation 1 0 true
