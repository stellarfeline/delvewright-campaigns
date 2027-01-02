tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^0 ^0 ~-10 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[0.9231f,-4.6154f,0f],Body:[0f,0f,0f],RightArm:[-85.0769f,0.7692f,0f],LeftArm:[-60f,-15f,0f],RightLeg:[-20f,0f,4f],LeftLeg:[20f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~-10 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-0.1738f,1.6473f,1.3805f],left_rotation:[0.2478f,-0.5142f,-0.3565f,0.7397f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
