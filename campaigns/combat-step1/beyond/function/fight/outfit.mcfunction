clear @s
item replace entity @s hotbar.0 with minecraft:iron_sword[minecraft:custom_data={cs_sword:1b},minecraft:item_model="combat-step1:blade",minecraft:custom_model_data={floats:[0f],flags:[true]},minecraft:attack_range={max_reach:0f},minecraft:attribute_modifiers=[],minecraft:unbreakable={},minecraft:enchantments={"combat-step1:fight/click":1},minecraft:enchantment_glint_override=false,minecraft:tooltip_display={hide_tooltip:true},minecraft:custom_name={"text":"剑  Sword","italic":false},minecraft:swing_animation={type:"whack",duration:24},minecraft:piercing_weapon={deals_knockback:false}]
function combat-step1:fight/sips_full
scoreboard players set @s cs_mode_shown -1
scoreboard players set @s cs_frame_shown -1
