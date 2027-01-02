tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^1.054 ^0 ~ 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[10f,30f,0f],Body:[0f,0f,0f],RightArm:[-90f,60f,0f],LeftArm:[-45f,10f,0f],RightLeg:[-38f,0f,24f],LeftLeg:[-38f,0f,-24f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~ 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-1.1517f,1.7472f,0.5259f],left_rotation:[-0.1311f,0.4427f,-0.2519f,0.8505f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
