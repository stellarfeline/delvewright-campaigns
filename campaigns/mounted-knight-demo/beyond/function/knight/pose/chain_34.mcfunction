tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^0 ^0 ~10 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[2.4615f,-12.3077f,0f],Body:[0f,0f,0f],RightArm:[-83.5385f,35.3846f,0f],LeftArm:[-60f,-15f,0f],RightLeg:[-20f,0f,4f],LeftLeg:[20f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~10 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-1.2479f,1.6184f,1.1447f],left_rotation:[-0.3945f,0.8046f,0.1953f,-0.3985f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
