tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^0 ^0 ~55 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[16f,-45f,0f],Body:[0f,0f,0f],RightArm:[-60f,10f,0f],LeftArm:[-50f,0f,0f],RightLeg:[26f,0f,4f],LeftLeg:[-26f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~55 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-0.4515f,1.6044f,0.678f],left_rotation:[-0.0594f,-0.3368f,0.1632f,0.9254f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
