tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^1.002 ^0 ~ 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[0f,0f,0f],Body:[0f,0f,0f],RightArm:[-52.5f,25f,0f],LeftArm:[-45f,10f,0f],RightLeg:[-38f,0f,24f],LeftLeg:[-38f,0f,-24f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~ 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-0.7093f,2.6519f,0.854f],left_rotation:[0.2028f,0.7387f,-0.1702f,-0.6198f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
