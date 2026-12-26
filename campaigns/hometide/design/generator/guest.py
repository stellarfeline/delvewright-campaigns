"""The Guest of Honour, and its first fall."""
import town
from dsl import *

GUEST = {"id": "wave/guest", "anchor": "anchor/node-harbour", "tier": "boss", "mobs": [
    {"entity": "minecraft:zombie", "name": "The Guest of Honour", "count": 1,
     "attributes": {"attack_damage": 10, "follow_range": 48, "max_health": 300, "movement_speed": 0.15}}]}


def part():
    return {
        "quests": [quest("the-guest", 3, "Bring the Guest of Honour down.", [
            task("kill", "bring-it-down", "harbour", "Defeat the Guest of Honour", "In the harbour.", wave="wave/guest",
                 told=beat("loses", "For the first time in three hundred years, the Guest of Honour falls.", "wave/guest"))],
            "the-rush", opens=beat("arrives", "The Guest of Honour has come ashore.", "wave/guest"),
            done=[flag("guest-felled"), *town.tide_in(),
                  scene("guest/fallen", "\"Well, that was something. It doesn't die, though. There's your boat. Or will "
                        "you stay? As you can see, we're short of hands.\"")])],
        "waves": [GUEST]}
