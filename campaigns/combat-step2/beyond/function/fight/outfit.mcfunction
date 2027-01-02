clear @s minecraft:iron_sword
clear @s minecraft:bow
clear @s minecraft:arrow
clear @s minecraft:potion
clear @s minecraft:glass_bottle
clear @s minecraft:shield
item replace entity @s weapon.offhand with minecraft:shield[minecraft:item_model="combat-step2:shield",minecraft:unbreakable={},minecraft:blocks_attacks={"block_delay_seconds": 0.3, "block_sound": "minecraft:item.shield.block", "disabled_sound": "minecraft:item.shield.break", "item_damage": {"threshold": 0, "base": 0, "factor": 0}, "damage_reductions": [{"type": "minecraft:mob_attack", "base": 0, "factor": 1}, {"type": "minecraft:mob_attack_no_aggro", "base": 0, "factor": 0.6}, {"type": "#minecraft:is_projectile", "base": 0, "factor": 1}]},minecraft:use_effects={speed_multiplier:0.5f,can_sprint:false},minecraft:tooltip_display={hide_tooltip:true},minecraft:custom_name={"text":"盾  Shield","italic":false}]
execute if score @s cs_mode matches 0 run item replace entity @s hotbar.0 with minecraft:iron_sword[minecraft:custom_data={cs_sword:1b},minecraft:item_model="combat-step2:blade",minecraft:custom_model_data={floats:[0f],flags:[false]},minecraft:attack_range={max_reach:0f},minecraft:attribute_modifiers=[],minecraft:unbreakable={},minecraft:enchantments={"combat-step2:fight/click":1},minecraft:enchantment_glint_override=false,minecraft:tooltip_display={hide_tooltip:true},minecraft:custom_name={"text":"剑  Sword","italic":false},minecraft:swing_animation={type:"whack",duration:24},minecraft:piercing_weapon={deals_knockback:false}]
execute if score @s cs_mode matches 1 run item replace entity @s hotbar.0 with minecraft:iron_sword[minecraft:unbreakable={},minecraft:custom_data={cs_plain:1b}]
execute if score @s cs_mode matches 1 run item replace entity @s hotbar.2 with minecraft:bow[minecraft:unbreakable={},minecraft:enchantments={"minecraft:infinity":1}]
execute if score @s cs_mode matches 1 run item replace entity @s hotbar.8 with minecraft:arrow
function combat-step2:fight/sips_full
scoreboard players set @s cs_mode_shown -1
scoreboard players set @s cs_frame_shown -1
