tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^1.204 ^0.1 ~ 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[10f,10f,0f],Body:[0f,0f,0f],RightArm:[-47.5f,25f,0f],LeftArm:[-45f,10f,0f],RightLeg:[-38f,0f,24f],LeftLeg:[-38f,0f,-24f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~ 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-0.7104f,2.5712f,0.9215f],left_rotation:[0.1723f,0.7464f,-0.1446f,-0.6263f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
