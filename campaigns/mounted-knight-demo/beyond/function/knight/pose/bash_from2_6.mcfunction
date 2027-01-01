tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^-0.1 ^0 ~-40 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[8f,35f,0f],Body:[0f,0f,0f],RightArm:[-50f,30f,0f],LeftArm:[-40f,-40f,0f],RightLeg:[-20f,0f,4f],LeftLeg:[20f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~-40 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-0.6521f,1.5067f,0.5444f],left_rotation:[-0.1082f,-0.4881f,0.1874f,0.8455f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
