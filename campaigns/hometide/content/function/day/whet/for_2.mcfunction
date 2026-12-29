# As the one who is to have it.
scoreboard players set @s ht_has 2
execute if score blade-2 ht_day matches 1 run give @a[scores={ht_has=2}] minecraft:copper_axe[minecraft:item_model="minecraft:iron_axe",minecraft:item_name={translate:"item.minecraft.iron_axe"}]
execute if score blade-2 ht_day matches 3 run give @a[scores={ht_has=2}] minecraft:copper_axe[minecraft:item_model="minecraft:iron_axe",minecraft:item_name={translate:"item.minecraft.iron_axe"},minecraft:enchantment_glint_override=true]
scoreboard players set @s ht_has 1
