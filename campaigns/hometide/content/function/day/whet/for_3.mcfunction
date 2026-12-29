# As the one who is to have it.
scoreboard players set @s ht_has 2
execute if score blade-3 ht_day matches 1 run give @a[scores={ht_has=2}] minecraft:copper_sword[minecraft:item_model="minecraft:iron_sword",minecraft:item_name={translate:"item.minecraft.iron_sword"}]
execute if score blade-3 ht_day matches 3 run give @a[scores={ht_has=2}] minecraft:copper_sword[minecraft:item_model="minecraft:iron_sword",minecraft:item_name={translate:"item.minecraft.iron_sword"},minecraft:enchantment_glint_override=true]
scoreboard players set @s ht_has 1
