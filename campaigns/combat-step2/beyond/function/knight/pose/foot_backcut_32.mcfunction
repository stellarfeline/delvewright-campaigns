tp @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] ^ ^-0.05 ^0 ~ 0
data modify entity @e[type=minecraft:armor_stand,tag=kd_rider,limit=1,sort=arbitrary] Pose set value {Head:[24f,0f,0f],Body:[0f,0f,0f],RightArm:[-45f,20f,0f],LeftArm:[-60f,-15f,0f],RightLeg:[18f,0f,4f],LeftLeg:[-18f,0f,-4f]}
rotate @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] ~ 0
data modify entity @e[type=minecraft:item_display,tag=kd_weapon,limit=1,sort=arbitrary] transformation set value {translation:[-0.6784f,1.1262f,1.1639f],left_rotation:[-0.3601f,0.6633f,0.313f,-0.5766f],scale:[3.8184f,3.8184f,3.0547f],right_rotation:[0f,0f,0f,1f]}
