kill @e[tag=cs,type=!minecraft:player]
execute positioned {{pos:anchor/node-camp}} positioned ~-8 ~ ~24 run summon minecraft:marker ~ ~ ~ {Tags:["cs","cs_post"]}
execute positioned {{pos:anchor/node-camp}} positioned ~-8 ~ ~24 run summon minecraft:marker ~ ~ ~ {Tags:["cs","cs_aim"]}
execute positioned {{pos:anchor/node-camp}} positioned ~-8 ~ ~24 run summon minecraft:marker ~ ~ ~ {Tags:["cs","cs_push"]}
execute positioned {{pos:anchor/node-camp}} positioned ~-8 ~ ~24 run summon minecraft:interaction ~ ~ ~ {Tags:["cs","cs_target","cs_post_body"],width:0.7f,height:2f}
execute positioned {{pos:anchor/node-camp}} positioned ~-8 ~ ~24 run summon minecraft:block_display ~ ~ ~ {Tags:["cs","cs_beam"],block_state:{Name:"minecraft:stripped_spruce_log",Properties:{axis:"z"}},teleport_duration:1,view_range:3f,transformation:{translation:[-0.25f,-0.25f,0f],left_rotation:[0f,0f,0f,1f],scale:[0.5f,0.5f,4.1f],right_rotation:[0f,0f,0f,1f]}}
execute positioned {{pos:anchor/node-camp}} positioned ~-8 ~ ~24 run summon minecraft:block_display ~ ~ ~ {Tags:["cs","cs_beam"],block_state:{Name:"minecraft:red_wool"},teleport_duration:1,view_range:3f,transformation:{translation:[-0.31f,-0.31f,4.05f],left_rotation:[0f,0f,0f,1f],scale:[0.62f,0.62f,0.55f],right_rotation:[0f,0f,0f,1f]}}
execute positioned {{pos:anchor/node-camp}} positioned ~-8 ~ ~24 run summon minecraft:block_display ~ ~ ~ {Tags:["cs","cs_beam"],block_state:{Name:"minecraft:iron_block"},teleport_duration:1,view_range:3f,transformation:{translation:[-0.28f,-0.28f,1.2f],left_rotation:[0f,0f,0f,1f],scale:[0.56f,0.56f,0.22f],right_rotation:[0f,0f,0f,1f]}}
execute positioned {{pos:anchor/node-camp}} positioned ~-8 ~ ~24 run summon minecraft:block_display ~ ~ ~ {Tags:["cs","cs_beam"],block_state:{Name:"minecraft:iron_block"},teleport_duration:1,view_range:3f,transformation:{translation:[-0.28f,-0.28f,2.8f],left_rotation:[0f,0f,0f,1f],scale:[0.56f,0.56f,0.22f],right_rotation:[0f,0f,0f,1f]}}
execute positioned {{pos:anchor/node-camp}} positioned ~6 ~ ~20 run summon minecraft:marker ~ ~ ~ {Tags:["cs","cs_dummy"]}
execute positioned {{pos:anchor/node-camp}} positioned ~6 ~ ~20 run summon minecraft:husk ~ ~ ~ {Tags:["cs","cs_target","cs_dummy_body"],NoAI:1b,Silent:1b,NoGravity:1b,PersistenceRequired:1b,IsBaby:0b,CanPickUpLoot:0b,Health:1000f,attributes:[{id:"minecraft:max_health",base:1000},{id:"minecraft:armor",base:0},{id:"minecraft:knockback_resistance",base:1}],active_effects:[{id:"minecraft:invisibility",amplifier:0b,duration:-1,show_particles:0b}]}
execute positioned {{pos:anchor/node-camp}} positioned ~6 ~ ~20 run summon minecraft:block_display ~ ~ ~ {Tags:["cs","cs_straw"],block_state:{Name:"minecraft:dark_oak_fence"},teleport_duration:1,view_range:3f,transformation:{translation:[-0.5f,0f,-0.5f],left_rotation:[0f,0f,0f,1f],scale:[1f,1f,1f],right_rotation:[0f,0f,0f,1f]}}
execute positioned {{pos:anchor/node-camp}} positioned ~6 ~ ~20 run summon minecraft:block_display ~ ~ ~ {Tags:["cs","cs_straw"],block_state:{Name:"minecraft:hay_block",Properties:{axis:"y"}},teleport_duration:1,view_range:3f,transformation:{translation:[-0.4f,0.62f,-0.3f],left_rotation:[0f,0f,0f,1f],scale:[0.8f,0.95f,0.6f],right_rotation:[0f,0f,0f,1f]}}
execute positioned {{pos:anchor/node-camp}} positioned ~6 ~ ~20 run summon minecraft:block_display ~ ~ ~ {Tags:["cs","cs_straw"],block_state:{Name:"minecraft:stripped_oak_log",Properties:{axis:"x"}},teleport_duration:1,view_range:3f,transformation:{translation:[-0.85f,1.2f,-0.09f],left_rotation:[0f,0f,0f,1f],scale:[1.7f,0.18f,0.18f],right_rotation:[0f,0f,0f,1f]}}
execute positioned {{pos:anchor/node-camp}} positioned ~6 ~ ~20 run summon minecraft:block_display ~ ~ ~ {Tags:["cs","cs_straw"],block_state:{Name:"minecraft:carved_pumpkin",Properties:{facing:"south"}},teleport_duration:1,view_range:3f,transformation:{translation:[-0.28f,1.57f,-0.28f],left_rotation:[0f,0f,0f,1f],scale:[0.56f,0.56f,0.56f],right_rotation:[0f,0f,0f,1f]}}
execute as @e[tag=cs_dummy] run rotate @s 180 0
execute as @e[tag=cs_straw] run rotate @s 180 0
execute positioned {{pos:anchor/node-camp}} positioned ~6 ~ ~20 run summon minecraft:text_display ~ ~3.1 ~ {Tags:["cs"],billboard:"center",text:"砍它  strike it"}
execute positioned {{pos:anchor/node-camp}} positioned ~18.5 ~ ~22 run summon minecraft:text_display ~ ~3.1 ~ {Tags:["cs"],billboard:"center",text:"在台阶和边上试翻滚  roll on steps and edges"}
execute positioned {{pos:anchor/node-camp}} positioned ~-8 ~ ~24 run setblock ~ ~ ~ minecraft:dark_oak_fence
execute positioned {{pos:anchor/node-camp}} positioned ~-8 ~ ~24 run setblock ~ ~1 ~ minecraft:dark_oak_fence
execute positioned {{pos:anchor/node-camp}} positioned ~-8 ~ ~24 run setblock ~ ~2 ~ minecraft:lantern
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~18 run setblock ~ ~0 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~19 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~19 run setblock ~ ~1 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~20 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~20 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~20 run setblock ~ ~2 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~21 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~21 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~21 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~22 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~22 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~22 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~23 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~23 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~23 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~24 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~24 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~17 ~ ~25 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~18 run setblock ~ ~0 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~19 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~19 run setblock ~ ~1 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~20 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~20 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~20 run setblock ~ ~2 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~21 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~21 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~21 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~22 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~22 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~22 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~23 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~23 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~23 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~24 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~24 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~18 ~ ~25 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~18 run setblock ~ ~0 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~19 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~19 run setblock ~ ~1 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~20 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~20 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~20 run setblock ~ ~2 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~21 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~21 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~21 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~22 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~22 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~22 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~23 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~23 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~23 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~24 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~24 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~19 ~ ~25 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~18 run setblock ~ ~0 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~19 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~19 run setblock ~ ~1 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~20 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~20 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~20 run setblock ~ ~2 ~ minecraft:stone_brick_stairs[facing=south]
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~21 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~21 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~21 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~22 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~22 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~22 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~23 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~23 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~23 run setblock ~ ~2 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~24 run setblock ~ ~0 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~24 run setblock ~ ~1 ~ minecraft:stone_bricks
execute positioned {{pos:anchor/node-camp}} positioned ~20 ~ ~25 run setblock ~ ~0 ~ minecraft:stone_bricks
