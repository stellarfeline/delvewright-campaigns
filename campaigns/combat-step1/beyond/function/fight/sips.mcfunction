execute store result score #n cs if items entity @s hotbar.1 *[minecraft:custom_data~{cs_flask:1b}]
execute unless score #n cs = @s cs_sips run scoreboard players set @s cs_sips_t 0
scoreboard players operation @s cs_sips = #n cs
execute if score @s cs_sips matches ..4 run scoreboard players add @s cs_sips_t 1
execute if score @s cs_sips_t matches 300.. if score @s cs_act matches 0 run function combat-step1:fight/sips_full
execute if score #second cs matches 0 positioned {{pos:anchor/node-camp}} if entity @s[distance=..9] run function combat-step1:fight/at_camp
execute if score #second cs matches 1 run clear @s minecraft:iron_sword[!minecraft:custom_data~{cs_sword:1b}]
