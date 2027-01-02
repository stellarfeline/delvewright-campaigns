tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^0 ^0 ~-42 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[6f,30f,0f],Body:[0f,0f,0f],RightArm:[-82f,-45f,0f],LeftArm:[-60f,-15f,0f],RightLeg:[26f,0f,4f],LeftLeg:[-26f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~-42 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[0.2692f,1.701f,0.3976f],left_rotation:[-0.1053f,0.2817f,-0.334f,0.8933f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
