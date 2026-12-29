# As the one who is to have it.
scoreboard players set @s ht_has 2
execute if score blade-4 ht_day matches 1 run give @a[scores={ht_has=2}] minecraft:copper_hoe[minecraft:item_model="minecraft:crossbow",minecraft:item_name={translate:"item.minecraft.crossbow"}]
execute if score blade-4 ht_day matches 3 run give @a[scores={ht_has=2}] minecraft:copper_hoe[minecraft:item_model="minecraft:crossbow",minecraft:item_name={translate:"item.minecraft.crossbow"},minecraft:enchantment_glint_override=true]
scoreboard players set @s ht_has 1
