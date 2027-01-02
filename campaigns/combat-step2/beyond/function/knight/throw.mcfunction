execute store result score #give kd run attribute @s minecraft:knockback_resistance get 1000
scoreboard players operation #give kd *= #-1 kd
scoreboard players add #give kd 1000
scoreboard players operation #along kd *= #give kd
scoreboard players operation #up kd *= #give kd
scoreboard players operation #along kd /= #1000 kd
scoreboard players operation #up kd /= #1000 kd
scoreboard players operation #along cs = #along kd
scoreboard players operation #up cs = #up kd
function combat-step2:fight/throw
