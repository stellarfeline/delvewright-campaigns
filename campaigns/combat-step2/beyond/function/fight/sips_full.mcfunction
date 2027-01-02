clear @s *[minecraft:custom_data~{cs_flask:1b}]
item replace entity @s hotbar.1 with minecraft:potion[minecraft:custom_data={cs_flask:1b},minecraft:max_stack_size=5,!minecraft:use_remainder,minecraft:consumable={consume_seconds:1.4f,animation:"drink",has_consume_particles:false},minecraft:use_effects={speed_multiplier:0.35f},minecraft:potion_contents={custom_color:14175532,custom_effects:[{id:"minecraft:instant_health",amplifier:1b,duration:1}]},minecraft:tooltip_display={hide_tooltip:true},minecraft:custom_name={"text":"药瓶  Flask","italic":false}] 5
scoreboard players set @s cs_refill 0
