"""What the whole campaign shares: the world, the one class, and the first beat on the quay."""
import day
from dsl import *

# The seed is the festival's: the site is its site, down to the ground a seed lays.
WORLD = {
    "title": "Hometide", "areas": [], "seed": 20261028, "target_minutes": 150, "languages": ["zh-cn"],
    "theme": "A cheerful harbour town on the day of its yearly homecoming.",
    "premise": "Come by boat for the Hometide festival, lend a hand with the lamps and the barrels, and stay to supper.",
    "time": {"daytime": 1000}, "weather": "clear",
    "horizon": {"base": "ocean", "attributes": {"audio/background_music": {}}}, "boundary": {"margin": 8},
    "respawn_wait": {"seconds": 20, "when": gate(["first-fire-lit"])},  # by night, with others still standing; by day a fall costs nothing
    "view_distance": 30}

# One class: by day nobody is armed, and by night the weapons are on the rack.
CLASSES = {"classes": [{"id": "class/guest", "name": "A Guest", "blurb": "You came for the festival.",
                        "kit": [{"item": "minecraft:bread", "count": 16},
                                {"item": "minecraft:potion", "count": 4, "flask": True, "name": "Hometide Cordial",
                                 "contents": {"potion": "minecraft:strong_healing"}}]}]}

CONTAINERS = {"decoration_notice": {
    "style": "chat", "text": "Leave the barrels, crates and cupboards alone. If you need something, your journal says where it is."}}

# The journal's own pages, as the town hands them to whoever comes ashore.
GUIDANCE = {"manual": {"title": "Notes for Our Guests", "pages": [
    "Welcome to Kelderby, and a happy Hometide!\n\nMaren meets every boat on the quay: see her first. The lamp on the square "
    "comes first. After that, help whoever you like, in any order, or nobody at all.",
    "Winches, ropes, wedges, grindstones, mats: look at the thing and press [[key|use]].\n\nIf you were given something to bring, hold it in "
    "your hand first.\n\nWhat you have taken on is written in this book.",
    "Bread when you are hungry. Hometide Cordial when you have taken a tumble.\n\nWhen you have done enough, talk to Maren at the "
    "long table, and supper begins."]}}

MAREN = ("the harbour mistress, who keeps the guest list", "seat every guest for supper",
         "brisk, kind, always counting heads")


def part():
    return {
        "quests": [quest("ashore", 1, "Land on the quay and be put to work.", [
            task("talk-to", "meet-maren", "quay", "Talk to Maren", "She is on the quay, holding the guest list.", npc="npc/maren",
                 told=beat("arrives", "The party comes ashore, and Maren is short of hands.", "npc/maren"))],
            opens=beat("arrives", "A boat comes in for the Hometide festival."),
            # she goes up to the long table herself, before their eyes: whoever follows her is there. At her seat the day's own body
            # takes over, in the same tick, on the same spot
            done=[walks("maren", "anchor/maren-seat", leave("maren"), spawn("maren-at-table"), speed=0.27)])],
        "people": [person("maren", "Maren", at("node-quay", 2, 0, 0), MAREN, {
            "ashore": [stands(at("node-quay", 2, 0, 0), "meeting the boats with her guest list", "maren-quay")],
            "first-lamp": GONE}, "hedda", "slim")],
        "dialogues": [talk("maren", node(
            "maren-quay", "Perfect timing, we're short of hands! Let me count you... good, all here. I'm Maren, I run the "
            "harbour. There's a lamp to go up over the long table. Straight up the main street, all the way to the square. "
            "After that, do as much as you like, or as little.",
            option("Happy to help.", "meet-maren", "You'll hang the lamp first."), option("Who else needs a hand?", next="maren-work")), node(
            "maren-work", "I've got it written down. Sigurd, in the bakery just below the square: the cooking. Further down the street, Tove: five "
            "lamps to hang. Half way down is the smithy, with Torvald inside and old weapons to sharpen, and Hanne just outside with her barrels. "
            "Brann's at the cathedral, looking for something. And the lighthouse wants its oil. The can's here on the quay, by the wall.",
            option("Happy to help.", "meet-maren", "You'll hang the lamp first.")))]}
