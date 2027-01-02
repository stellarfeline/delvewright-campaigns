scoreboard players set @s kd_stag -18
attribute @s minecraft:movement_speed modifier remove combat-step2:stagger_speed
attribute @s minecraft:attack_speed modifier remove combat-step2:stagger_swing
attribute @s minecraft:attack_damage modifier remove combat-step2:stagger_harm
execute if items entity @s hotbar.0 minecraft:stick run item modify entity @s hotbar.0 [{"function":"minecraft:set_item","item":"minecraft:bow"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.1 minecraft:stick run item modify entity @s hotbar.1 [{"function":"minecraft:set_item","item":"minecraft:bow"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.2 minecraft:stick run item modify entity @s hotbar.2 [{"function":"minecraft:set_item","item":"minecraft:bow"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.3 minecraft:stick run item modify entity @s hotbar.3 [{"function":"minecraft:set_item","item":"minecraft:bow"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.4 minecraft:stick run item modify entity @s hotbar.4 [{"function":"minecraft:set_item","item":"minecraft:bow"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.5 minecraft:stick run item modify entity @s hotbar.5 [{"function":"minecraft:set_item","item":"minecraft:bow"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.6 minecraft:stick run item modify entity @s hotbar.6 [{"function":"minecraft:set_item","item":"minecraft:bow"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.7 minecraft:stick run item modify entity @s hotbar.7 [{"function":"minecraft:set_item","item":"minecraft:bow"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s hotbar.8 minecraft:stick run item modify entity @s hotbar.8 [{"function":"minecraft:set_item","item":"minecraft:bow"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if items entity @s weapon.offhand minecraft:stick run item modify entity @s weapon.offhand [{"function":"minecraft:set_item","item":"minecraft:bow"},{"function":"minecraft:set_components","components":{"minecraft:item_model":"minecraft:bow"}}]
execute if score @s cs_mode matches 0 if score @s cs_kind matches 3 run function combat-step2:fight/free
execute if score @s cs_mode matches 1 run function combat-step2:fight/sip_allowed
function combat-step2:fight/shield_up
