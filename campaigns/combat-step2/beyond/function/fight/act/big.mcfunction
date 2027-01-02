execute if score @s cs_t matches 6 run scoreboard players set @s cs_hard 1
execute if score @s cs_t matches 17 run scoreboard players set @s cs_hard 0
execute if score @s cs_t matches 14 run scoreboard players set @s cs_wind 0
execute if score @s cs_t matches 14 run execute at @s run playsound minecraft:entity.player.attack.sweep player @a ~ ~1 ~ 1.1 0.6
execute if score @s cs_t matches 14 run execute at @s run function combat-step2:fight/arc/big
execute if score @s cs_t matches 14 run function combat-step2:fight/strike/big
execute if score @s cs_t matches 15 run function combat-step2:fight/strike/big
execute if score @s cs_t matches 16 run function combat-step2:fight/strike/big
execute if score @s cs_t matches 1 run attribute @s minecraft:movement_speed modifier remove combat-step2:act
execute if score @s cs_t matches 1 run attribute @s minecraft:movement_speed modifier add combat-step2:act -0.55 add_multiplied_total
execute if score @s cs_t matches 14 run attribute @s minecraft:movement_speed modifier remove combat-step2:act
execute if score @s cs_t matches 10 run execute if score @s cs_ran matches 1 at @s rotated ~ 0 run function combat-step2:fight/go/big
execute if score @s cs_t matches 1 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 45
execute if score @s cs_t matches 2 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 46
execute if score @s cs_t matches 3 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 47
execute if score @s cs_t matches 4 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 48
execute if score @s cs_t matches 5 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 49
execute if score @s cs_t matches 6 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 50
execute if score @s cs_t matches 7 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 51
execute if score @s cs_t matches 8 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 52
execute if score @s cs_t matches 9 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 53
execute if score @s cs_t matches 14 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 54
execute if score @s cs_t matches 15 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 55
execute if score @s cs_t matches 16 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 56
execute if score @s cs_t matches 18 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 57
execute if score @s cs_t matches 19 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 58
execute if score @s cs_t matches 20 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 59
execute if score @s cs_t matches 21 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 60
execute if score @s cs_t matches 22 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 61
execute if score @s cs_t matches 23 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 62
execute if score @s cs_t matches 24 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 63
execute if score @s cs_t matches 25 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 64
execute if score @s cs_t matches 26 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 65
execute if score @s cs_t matches 27 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 66
execute if score @s cs_t matches 28 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 67
execute if score @s cs_t matches 29 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 68
execute if score @s cs_t matches 30 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 69
execute if score @s cs_t matches 31 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 70
execute if score @s cs_t matches 32 run execute if score @s cs_own matches 0 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 1 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 72
execute if score @s cs_t matches 2 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 73
execute if score @s cs_t matches 3 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 74
execute if score @s cs_t matches 4 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 75
execute if score @s cs_t matches 5 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 76
execute if score @s cs_t matches 6 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 77
execute if score @s cs_t matches 7 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 78
execute if score @s cs_t matches 8 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 79
execute if score @s cs_t matches 9 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 80
execute if score @s cs_t matches 10 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 81
execute if score @s cs_t matches 11 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 82
execute if score @s cs_t matches 12 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 83
execute if score @s cs_t matches 13 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 84
execute if score @s cs_t matches 14 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 85
execute if score @s cs_t matches 15 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 86
execute if score @s cs_t matches 16 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 87
execute if score @s cs_t matches 17 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 88
execute if score @s cs_t matches 18 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 89
execute if score @s cs_t matches 19 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 90
execute if score @s cs_t matches 20 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 91
execute if score @s cs_t matches 21 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 92
execute if score @s cs_t matches 22 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 93
execute if score @s cs_t matches 23 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 94
execute if score @s cs_t matches 24 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 95
execute if score @s cs_t matches 25 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 96
execute if score @s cs_t matches 26 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 97
execute if score @s cs_t matches 27 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 98
execute if score @s cs_t matches 28 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 99
execute if score @s cs_t matches 29 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 100
execute if score @s cs_t matches 30 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 101
execute if score @s cs_t matches 31 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 102
execute if score @s cs_t matches 32 run execute if score @s cs_own matches 1 run scoreboard players set @s cs_frame 0
execute if score @s cs_t matches 27 run scoreboard players set @s cs_open_b 1
execute if score @s cs_t matches 26 run scoreboard players set @s cs_open_r 1
execute if score @s cs_t matches 26 run function combat-step2:fight/shield_up
execute if score @s cs_t matches 33.. run function combat-step2:fight/free
