"""The night: the rack, the street downhill, the key and the sail, the harbour floor, the lock and the rush.

Every fight is a wave of ordinary bodies billed `elite`: a rest, or a party that has all fallen, sets a fight that still
stands back as it was, and a fight already won stays won. The street's fights are the way down it; those of the road, the
cathedral, the castle and the mud may be run past, and whoever is left of them comes to the quay when the lock is off
(`LEFT`). `devices.py` holds what the day prepared."""
import json

import devices
import endings
import guest
import hides
import sea
import town
from acts import *
from devices import S, box, lay, write
from dsl import *

TEXTURES = hides.TEXTURES

# --- the rack ----------------------------------------------------------------------

WEAPONS = [("The lamplighter's spear", "iron_spear", {"lunge": 3, "knockback": 1}, "Long reach. If you sharpened it by day, it also lunges.", []),
           ("The ferryman's great axe", "iron_axe", {"knockback": 2, "sharpness": 2}, "Slow and heavy. If you sharpened it by day, it also knocks them flying.", []),
           ("The cook's cleaver", "iron_sword", {"sweeping_edge": 3, "sharpness": 1}, "Comes with a pot lid for a shield. If you sharpened it by day, it also cuts a whole row.",
            [("shield", "The cook's pot lid", 1)]),
           ("The piper's crossbow", "crossbow", {"multishot": 1, "quick_charge": 2}, "Reaches an upstairs window. If you sharpened it by day, it also shoots three at a time.",
            [("arrow", None, 64), ("arrow", None, 64)])]


LASTS = {"minecraft:unbreakable": {}}  # an evening is longer than an iron blade: at the last fire nobody stands with a bare hand


RACK_FUNCTIONS = os.path.join(CAMPAIGN, "content", "function", "night", "rack")


def rack():
    """All four weapons hang there, always, and whoever presses one has it. A day's sharpening adds each one's move.

    One of each for each player: a second press gives nothing but arrows, to a crossbow that is running out of them. It goes to the first free
    place of the bag; if there is none it falls at their feet, theirs to pick up."""
    os.makedirs(RACK_FUNCTIONS, exist_ok=True)
    conditions, triggers = [{"id": "condition/rack-%s" % name, "subject": "player", "test": ["if score @s ht_rack matches %d" % v]}
                            for name, v in (("theirs", 1), ("taken", 0), ("short", 2))], []
    for k, (name, item, moves, tip, more) in enumerate(WEAPONS, 1):
        it = "minecraft:" + item
        with open(os.path.join(RACK_FUNCTIONS, "ask_%d.mcfunction" % k), "w") as f:
            f.write("\n".join(["# As whoever pressed it: 1 has none yet, 0 has one, 2 has one and few arrows.", "scoreboard objectives add ht_rack dummy", "scoreboard players set @s ht_rack 1"]
                              + ["execute if items entity @s %s %s run scoreboard players set @s ht_rack 0" % (slot, it) for slot in ("container.*", "weapon.offhand", "player.cursor")]
                              + (["execute store result score @s ht_arrows if items entity @s container.* minecraft:arrow", "execute if score @s ht_rack matches 0 if score @s ht_arrows matches ..31 run scoreboard players set @s ht_rack 2"]
                                 if item == "crossbow" else [])).replace('ht_rack 1\n', 'ht_rack 1\nscoreboard objectives add ht_arrows dummy\n', 1) + "\n")
        plain = {"type": "give-item", "item": it, "name": name, "carrier": "one", "components": LASTS}
        rest = [{"type": "give-item", "item": "minecraft:" + i, "count": n, "carrier": "one", **({"name": w, "components": LASTS} if w else {})} for i, w, n in more]
        only = lambda e, c, needs=(), forbids=(): dict(e, when={**gate(needs, forbids), "requires_conditions": ["condition/rack-" + c]})
        triggers.append({"id": "trigger/take-%s" % item.replace("_", "-"), "at": "anchor/rack-%d" % k, "on": {"on": "use"}, "once": False, "audience": "presser",
                         "prop": prop("dark_oak_fence[east=true,north=false,south=false,waterlogged=false,west=true]"), "highlight": {"within": 8},
                         "answers": {"not_yet": "The weapon rack. It's only for show."}, **gate(["first-fire-lit"]), "effects": [
                             dict(run("night/rack/ask_%d" % k), audience="actor"),
                             only(plain, "theirs", forbids=["weapons-sharp"]),
                             only(dict(plain, enchantments={"minecraft:" + m: v for m, v in moves.items()}), "theirs", ["weapons-sharp"]),
                             *(only(e, "theirs") for e in rest), *(only(e, "short") for e in rest if item == "crossbow"),
                             only(say(tip, "actionbar"), "theirs"), only(say("You have that one already.", "actionbar"), "taken")]})
    return conditions, triggers


# --- the bodies ----------------------------------------------------------------------

def blank(base, per, hp=20, dmg=5, speed=0.27, see=32):
    return {"entity": "minecraft:zombie", "count": {"base": base, "per_player": per},
            "attributes": {"max_health": hp, "attack_damage": dmg, "movement_speed": speed, "follow_range": see}}


CROWDS = [0]


def crowd(mob, chest=True):
    """The same bodies, each with a face and a shirt of its own; a shirt is worth a hair of armour, and is paid for in health."""
    count, out = mob["count"], []
    n = max(1, count["base"])
    for k in range(n):
        CROWDS[0] += 1
        wears = sea.dressed(CROWDS[0])
        if not chest:
            wears.pop("chest")
        more = count["per_player"] // n + (k < count["per_player"] % n)
        out.append(dict(mob, count={"base": 1, "per_player": more} if count["base"] else count, equipment={**mob.get("equipment", {}), **wears},
                        attributes=dict(mob["attributes"], max_health=mob["attributes"]["max_health"] - 0.5 * chest)))
    return out


def door(base, per, see=32):
    """It has taken a house's door off, and carries it before it."""
    return dict(blank(base, per, 34, 7, 0.23, see), equipment={
        "main_hand": "minecraft:shield", "off_hand": "minecraft:shield", "chest": "minecraft:iron_chestplate"})


def thrower(base=1, per=0):
    return dict(blank(base, per, 12, 3, 0.0, 18), entity="minecraft:drowned", equipment={"main_hand": "minecraft:trident"})


# the ones the party met by day: the same trade, the same tool, a little harder to put down
# (the armour their own coat is painted on (`sea.COATS`), the health of 40 less what that armour is worth, their tool, their pace)
NAMED = {"Hanne": ("chainmail", 37.5, "barrel", 0.29), "Torvald": ("golden", 37.5, "iron_axe", 0.26), "Brann": ("copper", 38.5, "lead", 0.27),
         "Sigurd": (None, 40, "cooked_chicken", 0.25), "Tove": ("diamond", 31.5, "lantern", 0.29)}


def named(who, see=32):
    coat, health, tool, speed = NAMED[who]
    wears = {"chest": "minecraft:%s_chestplate" % coat} if coat else {}
    return {"entity": "minecraft:zombie" if coat else "minecraft:husk", "name": who, "count": 1, "named": True,
            "attributes": {"max_health": health, "attack_damage": 6, "movement_speed": speed, "follow_range": see},
            "equipment": {"main_hand": "minecraft:" + tool, "head": sea.head(who.lower()), **wears}}


# wave: (where it gets up, who)
WAVES = {
    "low": ("low", [blank(6, 3, see=52)]),
    "upstairs": ("weaver-window", [thrower()]),
    "mid": ("mid", [blank(4, 2, see=52), door(2, 1, see=52), named("Torvald", 52)]),
    "eaves": ("eaves", [blank(2, 0, see=20)]),
    "hanne": ("hanne-comes", [blank(4, 2, see=44), named("Hanne", 44)]),
    "cooper": ("cooper-window", [thrower()]),
    "netloft": ("netloft-window", [thrower()]),
    "doors": ("doors", [door(3, 1, see=40), blank(3, 1, see=40)]),
    "road": ("node-road-16", [blank(2, 1, see=24)]),
    "road-high": ("node-road-35", [blank(2, 1, see=24)]),
    "nave": ("nave", [blank(4, 2, see=24)]),
    "stair": ("tower-foot", [blank(3, 1, see=40), named("Brann", 40)]),
    "gate": ("castle-gate", [blank(3, 2, see=32), named("Sigurd", 32)]),
    "tower": ("tower-top", [blank(2, 1, see=20)]),
    "yard": ("yard-back", [blank(3, 1, see=36)]),
    "home": ("low", [blank(4, 2, see=44), door(1, 1, see=44)]),  # on the street again, when the sail comes down it
    "mud": ("guest-shore", [blank(3, 2, see=32), named("Tove", 32)]),
    "rush-west": ("shore-west", [blank(4, 2, see=60)]),
    "rush-east": ("guest-shore", [blank(4, 2, see=60)]),
    "rush-town": ("doors", [blank(3, 2, see=60), door(1, 1, see=60)]),
}
# those a party may run past, and what comes down to the quay for each when the lock is off: (from where, who)
LEFT = {
    "upstairs": ("doors", [blank(1, 0, see=60)]), "cooper": ("doors", [blank(1, 0, see=60)]),
    "netloft": ("doors", [blank(1, 0, see=60)]), "eaves": ("doors", [blank(2, 0, see=60)]),
    "road": ("doors", [blank(2, 0, see=60)]), "road-high": ("doors", [blank(2, 0, see=60)]),
    "nave": ("shore-west", [blank(3, 1, see=60)]), "stair": ("shore-west", [blank(2, 0, see=60), named("Brann", 60)]),
    "gate": ("doors", [blank(2, 1, see=60), named("Sigurd", 60)]), "tower": ("doors", [blank(2, 0, see=60)]),
    "yard": ("doors", [blank(2, 0, see=60)]), "home": ("doors", [blank(2, 1, see=60)]), "mud": ("shore-west", [blank(2, 1, see=60), named("Tove", 60)])}
STREET = ["low", "mid", "hanne", "doors"]  # each has to be won before the party goes on
LATE = {"late-" + w: x for w, x in LEFT.items()}
LAST = [*devices.RUSH, *LATE]  # everyone the last fight sends
ALL = [*LEFT, *LAST]  # everyone who has to be down before the night goes on: a group somebody was near at the lock stays as it is
# They come to the quay one group after another, each from another side: (who, from where, what is heard and seen of them first).
WET = [("entity.generic.splash", 0.7), ("entity.drowned.ambient_water", 0.8)]
DOORS = [("entity.zombie.attack_wooden_door", 0.7), ("block.bell.use", 0.6)]
LIGHTS = [("soul_fire_flame", 90), ("splash", 120)]  # over the place they will come from, bright enough for the night
GROUPS = [(["rush-west"], "shore-west", WET), (["rush-town"], "doors", DOORS), (["rush-east"], "guest-shore", WET),
          (["late-" + w for w in LEFT if LEFT[w][0] == "doors"], "doors", DOORS),
          (["late-" + w for w in LEFT if LEFT[w][0] == "shore-west"], "shore-west", WET)]
AT_THE_QUAY = 45  # blocks from the last fire: nobody is sent while the whole party is farther away
SOON, PATIENCE = 8, 36  # half seconds after a group is called: the next may follow once few still stand, and follows whatever stands
FEW = 2  # few: this many more than the party counts
devices.WALKS += list(LATE)


def wave(id, anchor, mobs):
    return {"id": "wave/" + id, "anchor": "anchor/" + anchor, "tier": "elite", "mobs": [m for mob in mobs for m in (
        [{k: v for k, v in mob.items() if k != "named"}] if "named" in mob else crowd(mob, "chest" not in mob.get("equipment", {})))]}


def comes(w, *lines):
    """They get up out of the wet: water and a cold light stand where they come from in the moment they are there."""
    side = (WAVES.get(w) or LATE[w])[0]
    return [{"type": "spawn-wave", "wave": "wave/" + w}, *(puff(what, (side, 0, 1, 0), n, (1.8, 1.0, 1.8), 0.05) for what, n in LIGHTS), *lines]


def waits(name, anchor, near, waves, needs, lines=()):
    """Whoever is lying in wait there gets up when the party comes near, once, and not after the lock is off."""
    return {"id": "trigger/" + name, "at": "anchor/" + anchor, "on": {"on": "approach", "range": near}, "once": True,
            **gate(["first-fire-lit", *needs], ["lock-off"]), "effects": [e for w in waves for e in comes(w)] + list(lines)}


# --- the fires -------------------------------------------------------------------------

SAIL = "minecraft:white_banner"
HANDED = {"type": "give-item", "item": SAIL, "name": "The Sail", "carrier": "one"}


def guest_list(id, anchor, needs):
    """Beside each fire. Maren keeps everything left lying about: a sail nobody has any more is had back here."""
    s = endings.guest_list(id, anchor, needs)
    gone = {"requires_flags": ["flag/have-the-sail"], "forbids_flags": ["flag/lock-off"], "requires_conditions": ["condition/no-sail"]}
    s["offers"] = [{"label": "Take the sail back", "tooltip": "Somebody found it lying about.", **gone, "effects": [dict(HANDED, when=gone)]}, *s["offers"]]
    return s


def fire(anchor, last=False):
    """A fire the party may rest at from now on: what was cold ashes takes, to be seen and heard."""
    return [dict(bonfire(anchor), prompt="A Fire", rest_label="Rest", rest_tooltip="Heals you, and makes lamps, barrels, bell and dish "
                "ready again. Every fight you have not won starts over.", save_label="Don't rest, just save",
                save_tooltip="If you fall, you come back to this fire. Nothing else changes.", on_rest=cleared(devices.restored()) if last else [*devices.restored(), *starts_over()]),
            {"type": "set-block", "anchor": "anchor/" + anchor, "block": "minecraft:campfire[facing=north,lit=true,signal_fire=false,waterlogged=false]"},
            sound("item.firecharge.use", anchor, 2.0, 0.8), puff("flame", (anchor, 0, 1, 0), 40, (0.3, 0.4, 0.3), 0.03)]


BURNS = "The fire by the wall is burning. You can rest here."


def begins():
    """The first fire: what the turn ends on."""
    return [flag("first-fire-lit"), *fire("fire-square"), {"type": "set-checkpoint", "anchor": "anchor/fire-square"},
            run("night/clock"), when(run("day/whet/plain"), forbids=["weapons-sharp"]), *devices.restored(), built("dish-gate"),
            say("The weapons are on the rack. The only way out is down the main street, to the harbour.")]


# --- the quests ---------------------------------------------------------------------------

def reach(id, node, anchor, title, hint, told, radius=5, **own):
    return task("reach-anchor", id, node, title, hint, anchor="anchor/" + anchor, radius=radius, told=told, **own)


def gone(waves):
    """A fight that is over leaves nobody: whatever ends the story's step ends the fight too, whether or not it was fought."""
    return [{"type": "despawn-wave", "wave": "wave/" + w} for w in waves]


def down(id, node, w, title, hint, told, after, look=SHOWN):
    return task("kill", id, node, title, hint, wave="wave/" + w, after=["obj/" + after], told=told, look=look)


QUIET = {"announcement": "hidden"}


def street():
    on = "On the main street."
    return quest("the-street", 2, "Fight down the main street to the quay.", [
        reach("the-top-of-the-street", "street-1", "walk-1", "Go down the main street", "From the square, down towards the harbour.",
              beat("arrives", "The party leaves the square.")),
        down("the-first-of-them", "street-3", "low", "Defeat the first of them", on, beat("survives", "The first of the townsfolk go down."), "the-top-of-the-street"),
        reach("past-the-steps", "street-4", "walk-2", "Go on down the street", on, beat("arrives", "The party goes on down."), after=["obj/the-first-of-them"]),
        down("torvald-and-his", "street-6", "mid", "Defeat Torvald and the rest", on, beat("survives", "Torvald goes down."), "past-the-steps"),
        reach("past-the-smithy", "street-6", "walk-3", "Go on down the street", on, beat("arrives", "The party passes the smithy."), after=["obj/torvald-and-his"]),
        down("hanne-and-hers", "street-5", "hanne", "Defeat Hanne and the rest", "They are behind you.", beat("survives", "Hanne goes down laughing."), "past-the-smithy"),
        reach("half-way-down", "street-7", "walk-4", "Go on down the street", on, beat("arrives", "The party is half way down."), 4, after=["obj/hanne-and-hers"]),
        down("the-doors", "street-9", "doors", "Defeat the ones with the doors", on, beat("survives", "The way to the quay is open."), "half-way-down"),
        reach("down-to-the-quay", "quay", "node-quay", "Go to the quay", "At the bottom of the main street.",
              beat("learns", "The boat is chained, and its sail and its key are elsewhere."), 4, after=["obj/the-doors"])],
        "the-turn", opens=beat("opens", "The street is full of them."), done=[flag("street-won"), *gone(STREET)], after_each={
            "the-top-of-the-street": [*comes("low"), *comes("upstairs"), sound("entity.zombie.ambient", "low", 2.0, 0.6),
                                      say("They're coming up the steps!"),
                                      devices.if_up(say("The barrels! Pull the wedges!"), "casks-high")],
            "past-the-steps": [*comes("mid"), say("Torvald, from below: Gently with those. A chip in the edge would break my heart."),
                               devices.if_up(say("There are three more barrels right behind you."), "casks-low")],
            "past-the-smithy": [*comes("hanne"), *comes("cooper"), sound("entity.witch.celebrate", "hanne-comes", 2.0, 0.8),
                                say("Hanne, behind you: Hahaha! Wait for me!"),
                                devices.if_up(say("She has to pass under the lamp to reach you. Its cord is right here."), "lamp-4")],
            "hanne-and-hers": [*fire("fire-street"), say(BURNS)],
            "half-way-down": [*comes("doors"), *comes("netloft"), say("They have taken the doors off the houses to hide behind.")],
            "down-to-the-quay": [*fire("fire-road"), *fire("fire-castle"), *town.tide_out(),
                                 say(NOTE)]})


NOTE = "On the board: \"Sail lent to the castle for bunting. Brann has the key.\""


def key():
    return quest("the-key", 2, "Find the key in the cathedral.", [
        task("collect", "find-the-key", "cathedral", "Take the harbour key", "At the top of the cathedral's bell tower. A light burns there.",
             item="minecraft:trial_key", item_name="The Harbour Key", count=1, anchor="anchor/tower-key",
             told=beat("gains", "The party has the harbour key.", "item/harbour-key"))],
        "the-street", opens=beat("opens", "A light burns in the bell tower."),
        done=[flag("have-the-key"), *comes("stair"), say("Brann, on the stairs below: Up there! Left! No, right! ...It only goes one way, doesn't it."),
              devices.if_up(say("The bell rope is right beside you."), "bell")])


def sail():
    return quest("the-sail", 2, "Fetch the sail from the top of the castle.", [
        task("collect", "fetch-the-sail", "castle", "Take the sail", "On the castle's highest tower. The whole town can see it.",
             item=SAIL, item_name="The Sail", count=1, anchor="anchor/sail",
             told=beat("gains", "The party has the sail.", "item/the-sail"))],
        "the-street", opens=beat("opens", "The whole town can see the white sail."),
        done=[flag("have-the-sail"), *comes("yard"),
              say("The sail is heavy: whoever carries it hits weakly. Cover them, or drop it to fight."),
              say("If the sail gets lost, take it back at Maren's guest list, beside any fire.")])


def lock():
    return quest("the-lock", 2, "Undo the lock on the harbour floor.", [
        reach("onto-the-mud", "bay", "harbour-floor", "Go down to the harbour floor", "Down the slip from the quay, with the key and the sail. Once the lock is off, there is no rest until it is over.",
              beat("arrives", "The party walks where the sea was."), 4, needs=["have-the-key", "have-the-sail"]),
        task("interact", "undo-the-lock", "bay", "Use the lock", "On the chain, by the boat. You have the key. Hold the sail in your hand, and open it.",
             anchor="anchor/lock", prop=prop("iron_block"), needs=["have-the-key", "have-the-sail"], after=["obj/onto-the-mud"],
             requires_item=SAIL, takes_item=True,
             answers={"not_yet": "The lock needs its key, and the boat needs its sail.", "done": "The lock is off.",
                      "missing_item": "Hold the sail in your hand. Lost it? Try Maren's guest list, by a fire."},
             told=beat("opens", "The lock is off the boat."))],
        "the-key", ["the-key", "the-sail"], opens=beat("opens", "The anchor chain leads into the dark."),
        after_each={"onto-the-mud": [*comes("mud"), say("Tove, far off, with a lantern: Is somebody down there? Don't move! I'll bring you a light!"),
                                     devices.if_up(steps((40, lay(["mud"], "glowing", 30, 0))), "oil")]},
        done=[flag("lock-off"), put("last-stand", 1), run("night/rush_begins"),
              # a group nobody is near goes, and is owed at the quay; nobody sees one go. A tick or two for the conditions to be read
              steps((4, [x for w in LEFT for x in (
                  dict(run("night/ran_past_" + w), when={"requires_state": [{"op": "at-least", "state": "state/up-" + w, "value": 1}], "requires_conditions": ["condition/unseen-" + w]}),
                  dict(gone([w])[0], when={"requires_conditions": ["condition/unseen-" + w]}))])),
              sound("block.bell.use", "bell-rope", 8.0, 0.5),
              say("The lock is off. The whole town heard it."), say("Get up out of the harbour, onto the quay!"), devices.if_up(say("Two lamps hang over the quay. Pull their cords."), "lamp-1")])


def group(k):
    """One group: heard and seen where it will come from, and there two seconds later. Whoever it is stays owed until then."""
    who, side, noise = GROUPS[k]
    return {"id": "trigger/group-%d" % (k + 1), "on": {"on": "when", "condition": "condition/group-%d-is-next" % (k + 1)}, "once": False, "effects": [
        run("night/rush_called"), *(sound(n, side, 5.0, pitch, "hostile") for n, pitch in noise), *(puff(what, (side, 0, 2, 0), n, (2.0, 1.6, 2.0), 0.02) for what, n in LIGHTS),
        steps((20, [puff(what, (side, 0, 2, 0), n, (2.0, 1.6, 2.0), 0.02) for what, n in LIGHTS]), (40, [*(dict(comes(w)[0], when={"requires_conditions": ["condition/owes-" + w]}) for w in who), run("night/rush_came_%d" % (k + 1))]),
              (44, [*lay(who, "glowing", 5, 0), *(devices.if_up(e, "oil") for e in lay(who, "glowing", 30, 0))]))]}


def starts_over():
    """The party rests, or all of it has fallen, before the last of them is down: those still standing go, and are owed again. A
    group of which nobody stands is beaten for good."""
    standing = {"requires_state": [{"op": "at-least", "state": "state/last-stand", "value": 1}], "forbids_flags": ["flag/quay-fire-lit"]}
    return [dict(e, when=standing) for e in (put("last-stand", 1), run("night/rush_again"), *gone(ALL))]


LEFT_STANDING = "Defeat the townsfolk still standing"  # and over the screen, with their number


# The last fire is lit when all of them are down, and whoever comes back to it finds none of them, nor the Guest ashore.
CLEAR = [{"type": "despawn-wave", "wave": "wave/" + w} for w in ["doors", *ALL, "guest"]]


def cleared(bundle):
    """What a rest or a fall does at the last fire: the bundle, and then every one of them goes, whatever has happened."""
    return [*(e for e in bundle if e["type"] != "despawn-wave"), *CLEAR]


def rush():
    return quest("the-rush", 2, "Stand until the last of the townsfolk is down.", [
        task("when", "the-last-of-them", "quay", LEFT_STANDING, "They are all coming to the quay.",
                        condition="condition/all-down",
                        told=beat("survives", "The last of the townsfolk is down."))],
        "the-lock", opens=beat("arrives", "Every monster left in the town comes running."),
        done=[flag("quay-fire-lit"), run("night/rush_ends"), *fire("fire-quay", last=True), steps((40, [say(BURNS)])), *guest.arrives(), put("last-stand", 2), *gone(ALL)])


# --- the counts --------------------------------------------------------------------------------

EVERYWHERE = box("node-square", *town.EVERYWHERE["extent"])


def counted():
    """How many of each fight still stand, wherever they are."""
    return [{"id": "state/up-" + w, "scope": "party", "note": "Bodies of wave/%s still standing." % w,
             "counts": {"of": {"wave": "wave/" + w}, "region": EVERYWHERE}} for w in [*STREET, *ALL]]


STRAYS, NEAR, LOST = 12, 16, 16  # the last so many are looked after: nobody within so many blocks for so many half seconds
IN_SIGHT = 64  # a group with somebody of the party so near stays where it is when the lock comes off
WINDOWS, WAITS = ["upstairs", "cooper", "netloft"], 20  # no blade reaches these. The only ones left for so many half seconds, they climb down
NORTH = 400  # rows the box of the town above the street's fire is long


def seen(waves, condition):
    """The last few of a fight show through walls, so that nobody has to look for them."""
    return {"id": "trigger/" + condition, "on": {"on": "when", "condition": "condition/" + condition}, "once": False,
            "effects": lay(waves, "glowing", 2, 0)}


def functions():
    write("clock", "# The night's clock, every ten ticks: `beat` turns over, for what is done again and again.",
          "scoreboard objectives add %s dummy" % S,
          "execute store success score beat %s unless score beat %s matches 1" % (S, S), "schedule function {{own:night/clock}} 10t")
    bar = NAME + ":left"
    # the objective's own title, in the player's own language: the key is the line's (docs/reference/i18n.md of the engine)
    words = json.dumps({"translate": "delve.%s.obj.the-rush.the-last-of-them.title" % NAME, "fallback": LEFT_STANDING})
    n = lambda name, v, how="set": "scoreboard players %s %s %s %d" % (how, name, S, v)
    owe = lambda w: "owe-" + w
    write("rush_begins", "# Who is owed: the rush; whoever the party ran past is added after it (ran_past_*), unless somebody of the party is near enough to see them. How many are left, over everybody's screen, until none is.",
          *(n(owe(w), 1) for w in devices.RUSH), *(n(owe("late-" + w), 0) for w in LEFT), *(n("near-" + w, 0) for w in LEFT),
          *("execute as {{body:wave/%s}} at @s if entity @a[distance=..%d,gamemode=adventure] run %s" % (w, IN_SIGHT, n("near-" + w, 1)) for w in LEFT),
          'bossbar add %s ""' % bar, "bossbar set %s color red" % bar, "bossbar set %s max 40" % bar, n("rush", 1), n("age", PATIENCE), n("next", 0), n("came", 0),
          "schedule function {{own:night/rush_count}} 10t")
    for w in LEFT:
        write("ran_past_" + w, "# Some of these still stand where the party ran past them: they are owed at the quay.", n(owe("late-" + w), 1))
    write("rush_again", "# Whoever still stands is owed again; they are sent away after this.",
          *("execute if score {{score:state/up-%s}} matches 1.. run %s" % (w, n(owe(w), 1)) for w in LAST), *("execute if score {{score:state/up-%s}} matches 1.. run %s" % (w, n(owe("late-" + w), 1)) for w in LEFT), *("execute if score %s %s matches 2 run %s" % (owe(w), S, n(owe(w), 1)) for w in LAST),
          n("age", PATIENCE), n("next", 0), n("came", 0))
    write("rush_called", "# A group is on its way: the next one waits for it.", n("age", 0), n("next", 0))
    for k, (who, _, _) in enumerate(GROUPS):
        write("rush_came_%d" % (k + 1), "# These are sent: owed still, until they are seen to stand.", *("execute if score %s %s matches 1 run %s" % (owe(w), S, n(owe(w), 2)) for w in who), n("came", 1))
    more = lambda w: [(m["count"]["base"], m["count"]["per_player"]) if isinstance(m["count"], dict) else (m["count"], 0) for m in {**WAVES, **LATE}[w][1]]
    size = {w: (sum(b for b, _ in more(w)), sum(p for _, p in more(w))) for w in LAST}
    write("rush_count", "execute unless score rush %s matches 1 run return 0" % S, n("left", 0), n("standing", 0), n("owed", 0), n("group", 0),
          "# Whoever was sent is owed until the count of the living has them.",
          *(x for w in LAST for x in ("execute if score %s %s matches 2 if score {{score:state/up-%s}} matches 1.. run %s" % (owe(w), S, w, n(owe(w), 0)),
                                     "execute if score %s %s matches 2 if score age %s matches %d.. run %s" % (owe(w), S, S, SOON, n(owe(w), 0)))),
          "# Those standing, and those still to come: as many as the game will send for a party of this size.",
          *(x for w in ALL for x in ("execute store result score some %s run scoreboard players get {{score:state/up-%s}}" % (S, w),
                                     "scoreboard players operation standing %s += some %s" % (S, S))),
          "execute store result score few %s if entity @a[tag=!dw_cutscene]" % S, "scoreboard players operation more %s = few %s" % (S, S), n("more", 1, "remove"),
          "execute if score more %s matches ..-1 run %s" % (S, n("more", 0)), n("few", FEW, "add"),
          *(x for w in LAST for x in ("execute if score %s %s matches 1.. run %s" % (owe(w), S, n("owed", size[w][0], "add")),
                                     *["execute if score %s %s matches 1.. run scoreboard players operation owed %s += more %s" % (owe(w), S, S, S)] * size[w][1])),
          "scoreboard players operation left %s += standing %s" % (S, S), "scoreboard players operation left %s += owed %s" % (S, S),
          "# The next group is the first with somebody owed. It comes when few still stand, or after a while; and only to a party that is there.",
          *("execute if score %s %s matches 1 run %s" % (owe(w), S, n("group", k + 1)) for k in range(len(GROUPS) - 1, -1, -1) for w in GROUPS[k][0]),
          n("age", 1, "add"), n("next", 0),
          "execute if score age %s matches %d.. if score standing %s <= few %s run %s" % (S, SOON, S, S, n("next", 1)),
          "execute if score age %s matches %d.. run %s" % (S, PATIENCE, n("next", 1)),
          "execute positioned {{pos:anchor/fire-quay}} unless entity @a[distance=..%d,gamemode=adventure] run %s" % (AT_THE_QUAY, n("next", 0)),
          "execute store result bossbar %s value run scoreboard players get left %s" % (bar, S),
          'bossbar set %s name [%s,": ",{"score":{"name":"left","objective":"%s"}}]' % (bar, words, S),
          "bossbar set %s players @a" % bar,
          "# The last few, all of them sent and nobody else to come: whoever has lost the party is set after it again.",
          "scoreboard objectives add ht_away dummy", "scoreboard objectives add ht_called dummy", "scoreboard players set @a ht_called 0",
          *("execute if score left %s matches 1..%d if score owed %s matches 0 as {{body:wave/%s}} at @s run function {{own:night/last_looks}}" % (S, STRAYS, S, w) for w in ALL),
          "# `windows`: for how many half seconds nobody is left but those at a window, where no blade reaches.",
          "scoreboard players operation street %s = left %s" % (S, S),
          *(x for w in WINDOWS for x in ("execute store result score some %s run scoreboard players get {{score:state/up-%s}}" % (S, w),
                                         "scoreboard players operation street %s -= some %s" % (S, S))),
          "execute if score left %s matches 1.. if score street %s matches 0 run scoreboard players add windows %s 1" % (S, S, S),
          "execute unless score street %s matches 0 run scoreboard players set windows %s 0" % (S, S),
          "# `south`: for how many half seconds the last four or fewer are left and nobody of the party is up in the town.",
          "execute if score left %s matches 1..4 run scoreboard players add south %s 1" % (S, S),
          "execute unless score left %s matches 1..4 run scoreboard players set south %s 0" % (S, S),
          "execute positioned {{pos:anchor/rack-1}} positioned ~-200 ~-100 ~-251 if entity @a[dx=400,dy=250,dz=%d] run scoreboard players set south %s 0" % (NORTH - 1, S), "schedule function {{own:night/rush_count}} 10t")
    write("climb_down", "# Whoever is left at a window comes to the quay instead: the next group, and nobody stands until it does.",
          n("windows", 0), n("came", 0), n("next", 0), n("owed", 1), n("age", SOON))
    write("last_looks", "# As one of the last few. `ht_away`: for how long nobody of the party has been near it. `ht_called`: this player is the one it goes for.",
          "scoreboard players add @s ht_away 1", "execute if entity @a[distance=..%d,gamemode=adventure] run scoreboard players set @s ht_away 0" % NEAR,
          "execute unless score @s ht_away matches %d.. run return 0" % LOST, "scoreboard players set @s ht_away 0",
          "scoreboard players set @p[gamemode=adventure] ht_called 1")
    write("rush_ends", "scoreboard players set rush %s 0" % S, "bossbar remove %s" % bar)


def part():
    functions()
    hides.write()
    BEAT = "if score beat %s matches 1" % S
    score = lambda s, m: "score {{score:state/%s}} matches %s" % (s, m)
    carries = {"id": "trigger/sail-weighs", "on": {"on": "when", "condition": "condition/carries-the-sail"}, "once": False,
               "effects": [{"type": "give-effect", "effect": "minecraft:weakness", "seconds": 3, "amplifier": 0, "hide_particles": True}]}
    at_the_rack, taking = rack()
    return {
        "quests": [street(), key(), sail(), lock(), rush()],
        "waves": [wave(w, *x) for w, x in {**WAVES, **LATE}.items()],
        "state": [*counted(), {"id": "state/last-stand", "scope": "party", "initial": 0, "note": "0 not yet, 1 called, 2 they stand."}],
        "conditions": [
            *at_the_rack,
            {"id": "condition/night-beat", "subject": "party", "test": [BEAT],
             "note": "content/function/night/clock turns it over once a second."},
            {"id": "condition/carries-the-sail", "subject": "player", "test": [
                BEAT, flag_set("have-the-sail"), "if items entity @s container.* " + SAIL]},
            {"id": "condition/no-sail", "subject": "party", "test": ["unless items entity @a container.* " + SAIL]},
            *({"id": "condition/few-" + w, "subject": "party", "test": [BEAT, "if " + score("up-" + w, "1..2")]} for w in STREET),
            {"id": "condition/few-at-last", "subject": "party", "test": [BEAT, "if " + score("last-stand", "2"), "if score left %s matches 1..4" % S]},
            {"id": "condition/strays", "subject": "party", "test": [BEAT, "if " + score("last-stand", "2"), "if score south %s matches 40.." % S]},
            {"id": "condition/left-at-a-window", "subject": "party", "test": ["if " + score("last-stand", "2"), "if score windows %s matches %d.." % (S, WAITS)],
             "note": "Only those at an upstairs window are left, for ten seconds: night/rush_count."},
            {"id": "condition/last-looks-for", "subject": "player", "test": ["if " + score("last-stand", "2"), "if score @s ht_called matches 1"],
             "note": "One of the last few has had nobody near it for eight seconds: night/last_looks."},
            *({"id": "condition/owes-" + w, "subject": "party", "test": ["if score owe-%s %s matches 1" % (w, S)], "note": "content/function/night/rush_begins and rush_again set it."} for w in LAST),
            *({"id": "condition/group-%d-is-next" % (k + 1), "subject": "party", "test": ["if " + score("last-stand", "1"), "if score next %s matches 1" % S, "if score group %s matches %d" % (S, k + 1)],
               "note": "content/function/night/rush_count keeps it."} for k in range(len(GROUPS))),
            {"id": "condition/they-stand", "subject": "party", "test": ["if " + score("last-stand", "1"), "if score came %s matches 1" % S, "if score owed %s matches 0" % S, "if score age %s matches %d.." % (S, SOON)],
             "note": "Nobody is owed any more: whoever stands now is the last of them."},
            {"id": "condition/all-down", "subject": "party", "test": ["if " + score("last-stand", "2"), *("if " + score("up-" + w, "0") for w in ALL)]},
            *({"id": "condition/unseen-" + w, "subject": "party", "test": ["if score near-%s %s matches 0" % (w, S)], "note": "Nobody was near them when the lock came off: night/rush_begins."} for w in LEFT)],
        "triggers": [
            *taking, *(seen([w], "few-" + w) for w in STREET), seen(ALL, "few-at-last"),
            # a blow from somebody is what sets a body after them wherever it stands: it needs no sight of them
            {"id": "trigger/last-looks-for", "on": {"on": "when", "condition": "condition/last-looks-for"}, "once": False, "audience": "presser", "effects": [
                {"type": "damage", "amount": 1, "damage_type": "generic", "by": "actor", "audience": {"wave": "wave/" + w}} for w in ALL]},
            # nobody has to own the crossbow: the last at a window climb down, to be heard and seen, and come to the quay
            {"id": "trigger/climbs-down", "on": {"on": "when", "condition": "condition/left-at-a-window"}, "once": False, "effects": [
                put("last-stand", 1), run("night/climb_down"), *(dict(e, when={"requires_state": [{"op": "at-least", "state": "state/up-" + w, "value": 1}]}) for w in WINDOWS for e in (
                    run("night/ran_past_" + w), sound("entity.drowned.swim", WAVES[w][0], 3.0, 0.7, "hostile"),
                    puff("splash", (WAVES[w][0], 0, 1, 0), 60, (0.4, 0.8, 0.4), 0.1), *gone([w])))]},
            # the last few, left alone up in the town for twenty seconds, would never find the quay again: the silt takes them back
            {"id": "trigger/strays", "on": {"on": "when", "condition": "condition/strays"}, "once": False, "effects": [
                {"type": "damage", "amount": 1000, "damage_type": "generic", "audience": {"wave": "wave/" + w}, "in": box("rack-1", 200, 100, 129)}
                for w in ALL]},
            *(group(k) for k in range(len(GROUPS))), {"id": "trigger/the-rush-starts-over", "on": endings.WIPE, "once": False, "effects": starts_over()},
            carries, {"id": "trigger/they-stand", "on": {"on": "when", "condition": "condition/they-stand"}, "once": False, "effects": [put("last-stand", 2)]},
            {"id": "trigger/the-board", "at": "anchor/board-note", "on": {"on": "use"}, "once": False, "audience": "presser",
             "prop": prop("birch_trapdoor[facing=south,half=bottom,open=true,powered=false,waterlogged=false]"), "highlight": {"within": 6}, "effects": [say(NOTE)]},
            waits("under-the-eaves", "cord-5", 5, ["eaves"], []),
            waits("on-the-road", "node-road-14", 6, ["road"], ["street-won"]),
            waits("high-on-the-road", "node-road-33", 6, ["road-high"], ["street-won"]),
            waits("in-the-nave", "node-cathedral", 6, ["nave"], ["street-won"], [say("Something gets up from between the pews.")]),
            waits("at-the-gate", "bridge", 6, ["gate"], ["street-won"], [
                say("Sigurd, in the gate: You've hardly touched it! Have some more!"),
                devices.if_up(say("There is a mat before the gate. A dish on it would keep them busy."), "dish")]),
            waits("the-way-home", "walk-1", 7, ["home"], ["have-the-sail"], [say("More of them are coming up the street. They have seen the sail.")]),
            waits("on-the-tower", "wall-walk", 5, ["tower"], ["street-won"])],
        "shops": [*(guest_list(f, "list-" + f, ["street-won"]) for f in ("street", "road", "castle")),
                  endings.guest_list("quay-fire", "list-quay", ["quay-fire-lit"])]}
