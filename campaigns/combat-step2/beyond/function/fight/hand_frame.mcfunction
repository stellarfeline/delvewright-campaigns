scoreboard players operation @s cs_frame_shown = @s cs_frame
item modify entity @s hotbar.0 {"function":"minecraft:set_custom_model_data","floats":{"mode":"replace_all","values":[{"type":"minecraft:score","target":"this","score":"cs_frame"}]},"flags":{"mode":"replace_all","values":[false]}}
