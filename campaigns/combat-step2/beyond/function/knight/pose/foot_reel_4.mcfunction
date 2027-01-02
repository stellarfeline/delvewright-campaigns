tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^0 ^-0.25 ~ 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[-28f,0f,0f],Body:[0f,0f,0f],RightArm:[-120f,80f,0f],LeftArm:[-130f,-60f,0f],RightLeg:[-20f,0f,8f],LeftLeg:[24f,0f,-8f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~ 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-1.648f,2.3938f,0.3349f],left_rotation:[-0.2132f,0.9615f,0.0376f,-0.1695f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
