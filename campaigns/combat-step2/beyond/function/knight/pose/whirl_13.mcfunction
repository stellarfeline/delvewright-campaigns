tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^-0.05 ^0 ~-300 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[6f,0f,0f],Body:[0f,0f,0f],RightArm:[-65f,60f,0f],LeftArm:[-60f,-15f,0f],RightLeg:[26f,0f,4f],LeftLeg:[-26f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~-300 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-1.1752f,1.4519f,0.3658f],left_rotation:[-0.4445f,0.8915f,0.0389f,-0.078f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
