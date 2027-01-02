execute if score #lawn cs matches 1 run return 0
execute positioned {{pos:anchor/node-camp}} store success score #lawn cs run fill ~-29 ~-1 ~-7 ~29 ~-1 ~64 minecraft:grass_block strict
execute if score #lawn cs matches 1 run function combat-step1:fight/make
