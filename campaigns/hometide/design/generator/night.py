"""The night: the rack, the street, the key and the sail, the harbour floor, the lock and the rush."""
import endings
import town
from dsl import *

WEAPONS = [("The lamplighter's spear", "trident", "impaling"), ("The ferryman's great axe", "iron_axe", "sharpness"),
           ("The cook's cleaver", "iron_sword", "sweeping_edge"), ("The piper's crossbow", "crossbow", "quick_charge")]


def rack():
    """All four weapons, always there. A day's sharpening adds each one's move."""
    def offer(name, item, move):
        plain = {"type": "give-item", "item": "minecraft:" + item, "name": name}
        return {"label": name, **gate(["first-fire-lit"]),
                "effects": [when(plain, forbids=["weapons-sharp"]),
                            when(dict(plain, enchantments={"minecraft:" + move: 1}), ["weapons-sharp"])]}
    return {"id": "shop/rack", "anchor": "anchor/stable-counter", "title": "The Weapon Rack", "prop": prop("barrel"),
            "offers": [offer(*w) for w in WEAPONS]}


def wave(id, anchor, base, more, health=20, tier="ordinary"):
    return {"id": "wave/" + id, "anchor": "anchor/" + anchor, "tier": tier, "mobs": [
        {"entity": "minecraft:zombie", "count": {"base": base, "per_player": more},
         "attributes": {"attack_damage": 4, "follow_range": 32, "max_health": health, "movement_speed": 0.25}}]}


# Where the sail and the lock stand is borrowed: no anchor of the festival's site is both where the story wants them and
# somewhere a body can walk. The sail waits in the castle yard, not at the top (`stop-wall-walk`: DW0546); the lock is on
# the quayside of the harbour, not on its floor. The package that builds the town twice gives both their own anchors.


def part():
    return {
        "quests": [
            quest("the-street", 2, "Fight down the main street to the quay.", [
                task("kill", "clear-the-street", "street-5", "Defeat the townsfolk", "Down the main street.",
                     wave="wave/street", told=beat("survives", "The party fights down the main street.")),
                task("reach-anchor", "down-to-the-quay", "quay", "Go to the quay", "At the bottom of the main street.",
                     anchor="anchor/node-quay", radius=4,
                     told=beat("learns", "The boat is chained, and its sail and its key are elsewhere."))],
                "the-turn", opens=beat("opens", "The street is full of them."),
                after_each={"down-to-the-quay": [
                    scene("night/the-board", "Sail lent to the castle for bunting. Brann has the key."), *town.tide_out()]}),
            quest("the-key", 2, "Find the key in the cathedral.", [
                task("collect", "find-the-key", "cathedral", "Take the key", "In the cathedral.", item="minecraft:trial_key",
                     item_name="The Harbour Key", count=1, anchor="anchor/node-cathedral",
                     told=beat("gains", "The party has the harbour key.", "item/harbour-key"))],
                "the-street", done=[flag("have-the-key")], opens=beat("opens", "A light burns in the bell tower.")),
            quest("the-sail", 2, "Fetch the sail from the top of the castle.", [
                task("collect", "fetch-the-sail", "castle", "Take the sail", "At the top of the castle.",
                     item="minecraft:white_banner", item_name="The Sail", count=1, anchor="anchor/steward-note",
                     told=beat("gains", "The party has the sail.", "item/the-sail"))],
                "the-street", done=[flag("have-the-sail")], opens=beat("opens", "The whole town can see the white sail.")),
            quest("the-lock", 2, "Undo the lock on the harbour floor.", [
                task("interact", "undo-the-lock", "harbour", "Use the lock", "On the harbour floor, with the key and the sail.",
                     anchor="anchor/node-harbour", prop=prop("iron_block"), needs=["have-the-key", "have-the-sail"],
                     answers={"not_yet": "The lock wants its key, and the boat wants its sail.", "done": "The lock is off."},
                     told=beat("opens", "The lock is off the boat."))],
                "the-key", ["the-key", "the-sail"], opens=beat("opens", "The anchor chain leads into the dark."),
                done=[{"type": "spawn-wave", "wave": "wave/rush"}]),
            quest("the-rush", 2, "Stand until the last of the townsfolk is down.", [
                task("kill", "the-last-of-them", "quay", "Defeat every one of them", "They are coming to the quay.",
                     wave="wave/rush", told=beat("survives", "The last of the townsfolk is down."))],
                "the-lock", opens=beat("arrives", "Every monster left in the town comes running."),
                done=[flag("quay-fire-lit"), bonfire("finish-1"),
                      {"type": "spawn-wave", "wave": "wave/guest"},
                      scene("guest/stands", "The Guest of Honour stands up in the harbour, and waits.")])],
        "waves": [wave("street", "node-street-5", 4, 2), wave("rush", "node-quay", 6, 3)],
        "shops": [rack(), endings.guest_list("quay-fire", "finish-2", ["quay-fire-lit"])]}
