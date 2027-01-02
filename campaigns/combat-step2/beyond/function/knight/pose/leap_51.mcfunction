tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^-0.05 ^0 ~ 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[10f,0f,0f],Body:[0f,0f,0f],RightArm:[-65f,19f,0f],LeftArm:[-60f,-15f,0f],RightLeg:[24.5f,0f,5f],LeftLeg:[-27f,0f,-5f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~ 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-0.5741f,1.3462f,1.3121f],left_rotation:[0.3202f,-0.6022f,-0.3433f,0.6457f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
