tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^2.354 ^0 ~ 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[-20f,0f,0f],Body:[0f,0f,0f],RightArm:[-150f,80f,0f],LeftArm:[-150f,-80f,0f],RightLeg:[-60f,0f,15f],LeftLeg:[-20f,0f,-15f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~ 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-1.1662f,3.6907f,0.2944f],left_rotation:[0.2091f,0.943f,-0.056f,-0.2527f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
