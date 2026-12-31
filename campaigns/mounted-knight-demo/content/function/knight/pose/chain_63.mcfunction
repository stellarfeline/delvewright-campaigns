tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^0 ^0 ~-6 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[16f,4f,0f],Body:[0f,0f,0f],RightArm:[-72f,8f,0f],LeftArm:[-65f,20f,0f],RightLeg:[26f,0f,4f],LeftLeg:[-26f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~-6 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-0.5476f,1.2781f,1.3266f],left_rotation:[-0.4142f,0.6027f,0.3863f,-0.5621f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
