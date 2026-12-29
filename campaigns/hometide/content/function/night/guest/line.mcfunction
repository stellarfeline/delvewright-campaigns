# One step of the wave's way, over the ground as the wave goes over it (`runs_on`).
execute if block ~ ~0.2 ~ #minecraft:replaceable if block ~ ~-0.8 ~ #minecraft:replaceable positioned ~ ~-1 ~ run return run function {{own:night/guest/line_on}}
execute unless block ~ ~0.2 ~ #minecraft:replaceable unless block ~ ~1.2 ~ #minecraft:replaceable run return 0
execute unless block ~ ~0.2 ~ #minecraft:replaceable positioned ~ ~1 ~ run return run function {{own:night/guest/line_on}}
function {{own:night/guest/line_on}}
