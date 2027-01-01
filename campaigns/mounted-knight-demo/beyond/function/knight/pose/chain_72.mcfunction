tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^0 ^0 ~-3 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[8f,2f,0f],Body:[0f,0f,0f],RightArm:[-61f,19f,0f],LeftArm:[-62.5f,2.5f,0f],RightLeg:[20f,0f,4f],LeftLeg:[-20f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~-3 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-0.5657f,1.4587f,1.3026f],left_rotation:[0.25f,-0.6345f,-0.268f,0.6805f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
