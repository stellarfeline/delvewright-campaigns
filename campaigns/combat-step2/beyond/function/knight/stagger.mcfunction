scoreboard players operation @s kd_stag = #stagger kd
attribute @s minecraft:movement_speed modifier remove combat-step2:stagger_speed
attribute @s minecraft:attack_speed modifier remove combat-step2:stagger_swing
attribute @s minecraft:attack_damage modifier remove combat-step2:stagger_harm
attribute @s minecraft:movement_speed modifier add combat-step2:stagger_speed -0.65 add_multiplied_total
attribute @s minecraft:attack_speed modifier add combat-step2:stagger_swing -0.9 add_multiplied_total
attribute @s minecraft:attack_damage modifier add combat-step2:stagger_harm -1 add_multiplied_total
execute if items entity @s hotbar.0 minecraft:potion run item modify entity @s hotbar.0 [{"function":"minecraft:set_item","item":"minecraft:glass_bottle"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:potion"}}]
execute if items entity @s hotbar.0 minecraft:bow run item modify entity @s hotbar.0 [{"function":"minecraft:set_item","item":"minecraft:stick"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.1 minecraft:potion run item modify entity @s hotbar.1 [{"function":"minecraft:set_item","item":"minecraft:glass_bottle"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:potion"}}]
execute if items entity @s hotbar.1 minecraft:bow run item modify entity @s hotbar.1 [{"function":"minecraft:set_item","item":"minecraft:stick"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.2 minecraft:potion run item modify entity @s hotbar.2 [{"function":"minecraft:set_item","item":"minecraft:glass_bottle"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:potion"}}]
execute if items entity @s hotbar.2 minecraft:bow run item modify entity @s hotbar.2 [{"function":"minecraft:set_item","item":"minecraft:stick"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.3 minecraft:potion run item modify entity @s hotbar.3 [{"function":"minecraft:set_item","item":"minecraft:glass_bottle"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:potion"}}]
execute if items entity @s hotbar.3 minecraft:bow run item modify entity @s hotbar.3 [{"function":"minecraft:set_item","item":"minecraft:stick"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.4 minecraft:potion run item modify entity @s hotbar.4 [{"function":"minecraft:set_item","item":"minecraft:glass_bottle"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:potion"}}]
execute if items entity @s hotbar.4 minecraft:bow run item modify entity @s hotbar.4 [{"function":"minecraft:set_item","item":"minecraft:stick"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.5 minecraft:potion run item modify entity @s hotbar.5 [{"function":"minecraft:set_item","item":"minecraft:glass_bottle"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:potion"}}]
execute if items entity @s hotbar.5 minecraft:bow run item modify entity @s hotbar.5 [{"function":"minecraft:set_item","item":"minecraft:stick"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.6 minecraft:potion run item modify entity @s hotbar.6 [{"function":"minecraft:set_item","item":"minecraft:glass_bottle"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:potion"}}]
execute if items entity @s hotbar.6 minecraft:bow run item modify entity @s hotbar.6 [{"function":"minecraft:set_item","item":"minecraft:stick"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.7 minecraft:potion run item modify entity @s hotbar.7 [{"function":"minecraft:set_item","item":"minecraft:glass_bottle"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:potion"}}]
execute if items entity @s hotbar.7 minecraft:bow run item modify entity @s hotbar.7 [{"function":"minecraft:set_item","item":"minecraft:stick"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.8 minecraft:potion run item modify entity @s hotbar.8 [{"function":"minecraft:set_item","item":"minecraft:glass_bottle"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:potion"}}]
execute if items entity @s hotbar.8 minecraft:bow run item modify entity @s hotbar.8 [{"function":"minecraft:set_item","item":"minecraft:stick"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s weapon.offhand minecraft:potion run item modify entity @s weapon.offhand [{"function":"minecraft:set_item","item":"minecraft:glass_bottle"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:potion"}}]
execute if items entity @s weapon.offhand minecraft:bow run item modify entity @s weapon.offhand [{"function":"minecraft:set_item","item":"minecraft:stick"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute at @s run playsound minecraft:entity.player.attack.knockback player @a ~ ~1 ~ 0.9 0.7
execute if score #stagger kd matches 13.. at @s run playsound minecraft:item.armor.equip_netherite player @a ~ ~1 ~ 1.2 0.6
execute if score #stagger kd matches ..12 rotated as @s run rotate @s ~ ~3
execute if score #stagger kd matches 13.. rotated as @s run rotate @s ~ ~7
execute if score @s cs_mode matches 0 run function combat-step2:fight/reeled
function combat-step2:fight/shield_down
