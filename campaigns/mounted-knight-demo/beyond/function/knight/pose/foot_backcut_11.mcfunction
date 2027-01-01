tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^0 ^0 ~30 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[6f,-20f,0f],Body:[0f,0f,0f],RightArm:[-72f,70f,0f],LeftArm:[-60f,-15f,0f],RightLeg:[-20f,0f,4f],LeftLeg:[20f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~30 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-1.2531f,1.5144f,0.2209f],left_rotation:[-0.492f,0.8695f,-0.0215f,0.038f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
