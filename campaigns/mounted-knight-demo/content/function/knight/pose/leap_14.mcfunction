tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^-0.32 ^0 ~ 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[10f,0f,0f],Body:[0f,0f,0f],RightArm:[-80f,60f,0f],LeftArm:[-60f,-15f,0f],RightLeg:[40f,0f,6f],LeftLeg:[-50f,0f,-6f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~ 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-1.3588f,1.9012f,-0.2096f],left_rotation:[-0.1874f,0.8455f,-0.1082f,0.4881f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
