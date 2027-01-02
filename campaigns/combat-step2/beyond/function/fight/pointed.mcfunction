scoreboard players set #pressed cs 1
execute if entity @s[tag=cs_mode_0] as @a[tag=cs_me,limit=1] run return run function combat-step2:fight/choose/mode_0
execute if entity @s[tag=cs_mode_1] as @a[tag=cs_me,limit=1] run return run function combat-step2:fight/choose/mode_1
execute if entity @s[tag=kd_set_bare] as @a[tag=cs_me,limit=1] run return run function combat-step2:knight/wear/bare
execute if entity @s[tag=kd_set_iron] as @a[tag=cs_me,limit=1] run return run function combat-step2:knight/wear/iron
execute if entity @s[tag=kd_set_diamond] as @a[tag=cs_me,limit=1] run return run function combat-step2:knight/wear/diamond
execute if entity @s[tag=kd_set_netherite] as @a[tag=cs_me,limit=1] run return run function combat-step2:knight/wear/netherite
