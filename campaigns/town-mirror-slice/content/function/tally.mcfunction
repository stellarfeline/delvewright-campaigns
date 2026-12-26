# The run's numbers. The words are the game's own names, so each client reads them
# in its own language.
scoreboard players set timed tms.clock 0
scoreboard players operation min tms.clock = halves tms.clock
scoreboard players set c120 tms.clock 120
scoreboard players set c2 tms.clock 2
scoreboard players operation sec tms.clock = halves tms.clock
scoreboard players operation min tms.clock /= c120 tms.clock
scoreboard players operation sec tms.clock %= c120 tms.clock
scoreboard players operation sec tms.clock /= c2 tms.clock
tellraw @a [{"text":"  "},{"translate":"block.minecraft.lantern","color":"gold"},{"text":"  "},{"score":{"name":"lamp","objective":"tms.clock"}},{"text":"     "},{"translate":"block.minecraft.barrel","color":"gold"},{"text":"  "},{"score":{"name":"cask","objective":"tms.clock"}},{"text":"     "},{"translate":"item.minecraft.iron_sword","color":"gold"},{"text":"  "},{"score":{"name":"hand","objective":"tms.clock"}},{"text":"     "},{"translate":"item.minecraft.clock","color":"gold"},{"text":"  "},{"score":{"name":"min","objective":"tms.clock"}},{"text":" : "},{"score":{"name":"sec","objective":"tms.clock"}}]
