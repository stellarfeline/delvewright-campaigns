tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^0 ^0 ~30 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[4f,-20f,0f],Body:[0f,0f,0f],RightArm:[-82f,70f,0f],LeftArm:[-60f,-15f,0f],RightLeg:[-20f,0f,4f],LeftLeg:[20f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~30 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-1.7773f,1.5896f,0.1873f],left_rotation:[-0.4458f,0.8941f,-0.0195f,0.039f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
