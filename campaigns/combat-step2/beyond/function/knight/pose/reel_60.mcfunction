tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^1.024 ^0.06 ~ 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[26f,0f,0f],Body:[0f,0f,0f],RightArm:[-31f,27.5f,0f],LeftArm:[-27.5f,2.5f,0f],RightLeg:[-38f,0f,24f],LeftLeg:[-38f,0f,-24f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~ 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-1.064f,1.8774f,1.3717f],left_rotation:[-0.0955f,0.838f,0.0608f,-0.5338f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
