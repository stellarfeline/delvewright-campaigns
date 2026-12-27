"""What the whole campaign shares: the world, the one class, and the first beat on the quay."""
import day
from dsl import *

# The seed is the festival's: the site is its site, down to the ground a seed lays.
WORLD = {
    "title": "Hometide", "areas": [], "seed": 20261028, "target_minutes": 150, "languages": [],
    "theme": "A cheerful harbour town on the day of its yearly homecoming.",
    "premise": "Come by boat for the Hometide festival, lend a hand with the lamps and the barrels, and stay to supper.",
    "time": {"daytime": 1000}, "weather": "clear",
    "horizon": {"base": "ocean", "attributes": {"audio/background_music": {}}}, "boundary": {"margin": 8},
    "view_distance": 30}

# One class: by day nobody is armed, and by night the weapons are on the rack.
CLASSES = {"classes": [{"id": "class/guest", "name": "A Guest", "blurb": "You came for the festival.",
                        "kit": [{"item": "minecraft:bread", "count": 16},
                                {"item": "minecraft:potion", "count": 4, "flask": True, "name": "Hometide Cordial",
                                 "contents": {"potion": "minecraft:strong_healing"}}]}]}

CONTAINERS = {"decoration_notice": {
    "style": "chat", "text": "The town's barrels, crates and cupboards are full of other people's things."}}

MAREN = ("the harbour mistress, who keeps the guest list", "seat every guest for supper",
         "brisk, kind, always counting heads")


def part():
    return {
        "quests": [quest("ashore", 1, "Land on the quay and be put to work.", [
            task("talk-to", "meet-maren", "quay", "Talk to Maren", "On the quay.", npc="npc/maren",
                 told=beat("arrives", "The party comes ashore, and Maren is short of hands.", "npc/maren"))],
            opens=beat("arrives", "A boat comes in for the Hometide festival."),
            # what the day will move is set out, up in the square and down the street
            done=[*day.STANDS, leave("maren")])],
        "people": [person("maren", "Maren", at("node-quay", 2, 0, 0), MAREN, {
            "ashore": [stands(at("node-quay", 2, 0, 0), "meeting the boats with her guest list", "maren-quay")],
            "first-lamp": GONE}, "hedda", "slim")],
        "dialogues": [talk("maren", node(
            "maren-quay", "Perfect timing, we're short of hands! There's a lamp wants hanging over the long table, up "
            "on the square, and after that as much or as little as you like.",
            option("Happy to help.", "meet-maren", "We'll start with the lamp.")))]}
