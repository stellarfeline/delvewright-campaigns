tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^-0.025 ^0 ~ 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[12f,0f,0f],Body:[0f,0f,0f],RightArm:[-47.5f,25f,0f],LeftArm:[-60f,-15f,0f],RightLeg:[16f,0f,4f],LeftLeg:[-16f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~ 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-0.6099f,1.3922f,1.1814f],left_rotation:[0.2204f,-0.6588f,-0.2282f,0.6822f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
