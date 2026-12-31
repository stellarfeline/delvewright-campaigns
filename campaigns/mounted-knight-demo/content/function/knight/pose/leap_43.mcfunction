tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^-0.1 ^0 ~ 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[20f,0f,0f],Body:[0f,0f,0f],RightArm:[-80f,8f,0f],LeftArm:[-60f,-15f,0f],RightLeg:[35f,0f,6f],LeftLeg:[-40f,0f,-6f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~ 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-0.5379f,1.1256f,1.162f],left_rotation:[0.5392f,-0.4941f,-0.5028f,0.4608f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
