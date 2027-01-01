execute if score #lawn kd matches 16383 run return 0
execute positioned {{pos:anchor/node-camp}} run fill ~-12 ~-1 ~-6 ~12 ~-1 ~6 minecraft:grass_block
execute unless score #lawn_0 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_0 kd run fill ~-111 ~-1 ~-111 ~111 ~-1 ~-96 minecraft:grass_block strict
execute unless score #lawn_1 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_1 kd run fill ~-111 ~-1 ~-95 ~111 ~-1 ~-80 minecraft:grass_block strict
execute unless score #lawn_2 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_2 kd run fill ~-111 ~-1 ~-79 ~111 ~-1 ~-64 minecraft:grass_block strict
execute unless score #lawn_3 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_3 kd run fill ~-111 ~-1 ~-63 ~111 ~-1 ~-48 minecraft:grass_block strict
execute unless score #lawn_4 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_4 kd run fill ~-111 ~-1 ~-47 ~111 ~-1 ~-32 minecraft:grass_block strict
execute unless score #lawn_5 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_5 kd run fill ~-111 ~-1 ~-31 ~111 ~-1 ~-16 minecraft:grass_block strict
execute unless score #lawn_6 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_6 kd run fill ~-111 ~-1 ~-15 ~111 ~-1 ~0 minecraft:grass_block strict
execute unless score #lawn_7 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_7 kd run fill ~-111 ~-1 ~1 ~111 ~-1 ~16 minecraft:grass_block strict
execute unless score #lawn_8 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_8 kd run fill ~-111 ~-1 ~17 ~111 ~-1 ~32 minecraft:grass_block strict
execute unless score #lawn_9 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_9 kd run fill ~-111 ~-1 ~33 ~111 ~-1 ~48 minecraft:grass_block strict
execute unless score #lawn_10 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_10 kd run fill ~-111 ~-1 ~49 ~111 ~-1 ~64 minecraft:grass_block strict
execute unless score #lawn_11 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_11 kd run fill ~-111 ~-1 ~65 ~111 ~-1 ~80 minecraft:grass_block strict
execute unless score #lawn_12 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_12 kd run fill ~-111 ~-1 ~81 ~111 ~-1 ~96 minecraft:grass_block strict
execute unless score #lawn_13 kd matches 1 positioned {{pos:anchor/node-field}} store success score #lawn_13 kd run fill ~-111 ~-1 ~97 ~111 ~-1 ~111 minecraft:grass_block strict
scoreboard players set #lawn kd 0
execute if score #lawn_0 kd matches 1 run scoreboard players add #lawn kd 1
execute if score #lawn_1 kd matches 1 run scoreboard players add #lawn kd 2
execute if score #lawn_2 kd matches 1 run scoreboard players add #lawn kd 4
execute if score #lawn_3 kd matches 1 run scoreboard players add #lawn kd 8
execute if score #lawn_4 kd matches 1 run scoreboard players add #lawn kd 16
execute if score #lawn_5 kd matches 1 run scoreboard players add #lawn kd 32
execute if score #lawn_6 kd matches 1 run scoreboard players add #lawn kd 64
execute if score #lawn_7 kd matches 1 run scoreboard players add #lawn kd 128
execute if score #lawn_8 kd matches 1 run scoreboard players add #lawn kd 256
execute if score #lawn_9 kd matches 1 run scoreboard players add #lawn kd 512
execute if score #lawn_10 kd matches 1 run scoreboard players add #lawn kd 1024
execute if score #lawn_11 kd matches 1 run scoreboard players add #lawn kd 2048
execute if score #lawn_12 kd matches 1 run scoreboard players add #lawn kd 4096
execute if score #lawn_13 kd matches 1 run scoreboard players add #lawn kd 8192
