"""The day's work, by night: the lamps let go by their cords, the casks let go by their wedges, the bell, a dish.

A device works only where the day set it up (`up`) and once until the party next rests (`restored`). It strikes the
waves in `WALKS` and no others: a new enemy that can walk the main street or the quay is added there.

What the day set up is a score of this campaign's own (`content/function/night/up/`), read as a condition, and not a flag:
the day's errands may be done in any order, and a flag of each that the night's effects read is an order the build has to
search (DW0927). Nothing on the main line rests on any of them."""
import os
import rigs
from acts import *
from dsl import *
from marks import CASKS, LAMPS, ROLLS

S = "ht_night"  # the night's own objective
FUNCTIONS = os.path.join(CAMPAIGN, "content", "function", "night")

RUSH = ["rush-west", "rush-east", "rush-town"]
# Whoever can be on the main street, and so below any cask: a party runs, and is followed. Those who stand at a window never
# come down, and those of the road, the cathedral and the castle do not come so far.
STREET = ["low", "mid", "eaves", "hanne", "doors", "home"]
WALKS = [*STREET, "mud", *RUSH]  # and under any lamp, those of the quay too; night.py adds everybody the last fight sends
DISH_MATS = (1, 2, 3)  # the lamps with a mat for a dish beside them (guest.py)
HALF = (4, 3, 4)  # a lamp's light: half the box
BURN, SMOULDER, CASK = 28, 6, 26
GUEST_LAMP, GUEST_CASK = 60, 45  # what they do to the Guest, before its coats take their part

NEEDS = {**{"lamp-%d" % n: "lamp-%d" % n for n in LAMPS}, **{"cask-%d" % n: "casks-%s" % rigs.run_of(n) for n in CASKS},
         "bell": "bell", "dish": "dish"}
SET_UP = [*dict.fromkeys(NEEDS.values()), "oil"]


def up(k):
    """What the day does when this is set up."""
    return run("night/up/" + k.replace("-", "_"))


def if_up(effect, k, state=()):
    return dict(effect, when={"requires_conditions": ["condition/up-" + k], **({"requires_state": list(state)} if state else {})})


def spent(k):
    return "spent-" + k


def box(anchor, *half):
    return {"anchor": "anchor/" + anchor, "extent": list(half)}


def strike(waves, amount, kind, where=None):
    """A blow credited to whoever let the thing go, on every body in the box."""
    return [{"type": "damage", "amount": amount, "damage_type": kind, "by": "actor",
             "audience": {"wave": "wave/" + w}, **({"in": where} if where else {})} for w in waves]


FALLS = ["lamp-%d" % n for n in LAMPS] + ["roll-%s-%d" % (side, k) for side, rows in ROLLS.items() for k in range(len(rows))]


def on_the_guest(mark, *effects):
    """What falls at `mark` falls on whatever is seen of the Guest there, wider than its own body: `night/guest/` has just
    looked, and a condition is read once a tick, so these come two ticks later."""
    return [dict(e, when={"requires_conditions": ["condition/guest-in-" + mark]}) for e in effects]


def lay(waves, effect, seconds, amplifier, where=None):
    e = {"type": "give-effect", "effect": "minecraft:" + effect, "seconds": seconds, "amplifier": amplifier, "hide_particles": True}
    return [dict(e, audience={"wave": "wave/" + w}, **({"in": where} if where else {})) for w in waves]


def restored():
    """What the day set up stands ready again. Every night fire does this, and saying it twice changes nothing."""
    out = []
    for n in LAMPS:
        a = "lamp-%d" % n
        out += [if_up(e, NEEDS[a]) for e in (put(spent(a), 0), clip(a, "hang"), run("day/lamps/lit_%d" % n))]
    for n in CASKS:
        a = "cask-%d" % n
        out += [if_up(e, NEEDS[a]) for e in (put(spent(a), 0), clip(a, "rest"), wedge(n))]
    out += [if_up(put(spent(k), 0), k) for k in ("bell", "dish")]
    out += [if_up(e, "dish") for n in DISH_MATS for e in (put(spent("dish-%d" % n), 0), clip("dish-%d" % n, "gone"))]
    import guest  # which is built out of this module
    return out + guest.stands_again()


def device(id, anchor, block, not_yet, key, effects):
    return {"id": "trigger/" + id, "at": "anchor/" + anchor, "on": {"on": "use"}, "once": False, "audience": "presser",
            "prop": prop(block), "answers": {"not_yet": not_yet}, "highlight": {"within": 8},
            **gate(["first-fire-lit"], state=[eq(spent(key), 0)]), "requires_conditions": ["condition/up-" + NEEDS[key]], "effects": [put(spent(key), 1), *effects]}


def lamp(n):
    a = "lamp-%d" % n
    where = box(a, *HALF)
    fire = [puff("flame", a, 90, (2.2, 0.3, 2.2), 0.03), puff("lava", a, 12, (2.0, 0.2, 2.0)),
            puff("large_smoke", a, 16, (1.8, 0.6, 1.8), 0.02)]
    burning = [row for k in range(1, 5) for row in (
        (rigs.FALL + 20 * k, fire + [sound("block.fire.ambient", a, 1.5), run("night/guest/light_%d" % n)] + strike(WALKS, SMOULDER, "fire", where)),
        (rigs.FALL + 20 * k + 2, on_the_guest(a, *strike(["guest"], SMOULDER, "fire"))))]
    return device("pull-lamp-%d" % n, "cord-%d" % n, "iron_chain[axis=y,waterlogged=false]", "The cord of a street lamp.", a, [steps(
        (0, [clip(a, "fall"), sound("block.chain.break", a, 2.0, 0.7)]),
        (rigs.FALL, [sound("block.glass.break", a, 2.0, 0.6), sound("entity.generic.explode", a, 1.2, 1.3),
                     puff("explosion", a, 4, (1.5, 0.5, 1.5)), *fire, *strike(WALKS, BURN, "fire", where), run("night/guest/lamp_%d" % n)]),
        (rigs.FALL + 2, on_the_guest(a, *strike(["guest"], GUEST_LAMP, "generic"), *lay(["guest"], "slowness", 3, 6))),
        *burning, (100, [run("night/lamps/out_%d" % n)]))])


WEDGE = "spruce_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]"


def wedge(n):
    """The barrel stands, and its wedge under it: by day as each is rolled up, by night whenever the party has rested."""
    return {"type": "set-block", "anchor": "anchor/wedge-%d" % n, "block": "minecraft:" + WEDGE}


def no_wedge(n):
    return {"type": "set-block", "anchor": "anchor/wedge-%d" % n, "block": "minecraft:air"}


def cask(n):
    a, side = "cask-%d" % n, rigs.run_of(n)
    rows = [(0, [clip(a, "roll"), sound("block.wood.break", a, 2.0, 0.7)])]
    for tick, mark in rigs.blows(n):
        where = box(mark, 2, 1, 1)
        # Nothing the game deals throws a body back: what lives is tossed off its feet instead, and lands slow.
        rows.append((tick, [sound("block.barrel.close", mark, 2.0, 0.55), puff("dust_plume", mark, 8, (1.0, 0.1, 0.3)),
                            *strike(STREET, CASK, "generic", where), *lay(STREET, "levitation", 1, 3, where),
                            *lay(STREET, "slowness", 4, 6, where), run("night/guest/cask_" + mark[len("roll-"):].replace("-", "_"))]))
        rows.append((tick + 2, on_the_guest(mark, *strike(["guest"], GUEST_CASK, "generic"), *lay(["guest"], "slowness", 4, 6), *lay(["guest"], "weakness", 4, 5))))
    foot = "roll-%s-%d" % (side, len(ROLLS[side]) - 1)
    rows.append((rigs.TICKS[n]["roll"], [sound("entity.zombie.break_wooden_door", foot, 1.5, 0.9), run("night/staves_" + side),
                                         puff("splash", foot, 60, (1.5, 0.3, 1.0))]))
    return device("let-go-" + a, "wedge-%d" % n, WEDGE, "That barrel is heavier than you are.", a, [no_wedge(n), steps(*rows)])


DAZED = ["nave", "stair"]


def bell():
    """One ring for dinner, one when it is over. They stand and listen to either."""
    return device("ring-the-bell", "bell-top", "iron_chain[axis=y,waterlogged=false]", "The bell rope.", "bell", [
        sound("block.bell.use", "bell-top", 4.0, 0.6), sound("block.bell.resonate", "bell-top", 4.0, 0.7),
        *lay(DAZED, "slowness", 15, 6), *lay(DAZED, "weakness", 15, 4), *lay(DAZED, "glowing", 15, 0),
        *lay(["guest"], "slowness", 10, 6), *lay(["guest"], "weakness", 10, 5), run("night/guest/dazed"),
        say("The bell rings. Everything in the cathedral stops and looks up.")])


AT_THE_GATE = ["gate"]


def dish():
    """A side dish on the mat before the gate."""
    return device("set-a-dish-down", "gate-mat", "white_carpet", "A mat before the castle gate.", "dish", [
        clip("dish-gate", "rest"), sound("block.decorated_pot.place", "gate-mat", 1.4, 1.1),
        *lay(AT_THE_GATE, "slowness", 14, 6), *lay(AT_THE_GATE, "weakness", 14, 4),
        say("A roast chicken, on the mat. Everyone at the gate stops to look at it."),
        steps((280, [clip("dish-gate", "gone"), sound("entity.generic.eat", "gate-mat", 1.4, 0.8)]))])


def write(name, *lines):
    path = os.path.join(FUNCTIONS, name + ".mcfunction")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("\n".join(lines) + "\n")


def functions():
    for k in SET_UP:
        write("up/" + k.replace("-", "_"), "scoreboard objectives add %s dummy" % S, "scoreboard players set up-%s %s 1" % (k, S))
    for n in LAMPS:
        write("lamps/out_%d" % n, "execute positioned {{pos:anchor/lamp-%d}} run setblock ~ ~4 ~ minecraft:air" % n)
    for side, rows in ROLLS.items():
        write("staves_" + side, 'execute positioned {{pos:anchor/roll-%s-%d}} run particle minecraft:block{block_state:"minecraft:barrel"} '
              "~ ~ ~ 1.4 0.7 0.7 0.05 140 force" % (side, len(rows) - 1))


def part():
    functions()
    slow = [if_up(e, "lamp-%d" % n, [eq(spent("lamp-%d" % n), 0)])
            for n in LAMPS for e in lay(WALKS, "slowness", 2, 3, box("lamp-%d" % n, *HALF))]
    return {
        "state": [{"id": "state/" + spent(k), "scope": "party", "initial": 0, "note": "1 once it has been used, until the party rests."}
                  for k in NEEDS],
        "conditions": [{"id": "condition/up-" + k, "subject": "party", "test": ["if score up-%s %s matches 1" % (k, S)],
                        "note": "The day set it up: content/function/night/up."} for k in SET_UP],
        "assemblies": [{"id": "assembly/dish-gate", "rig": "rig/%s-dish-chicken" % NAME, "at": {"anchor": "anchor/gate-mat"},
                        "facing": "south", "initial": "gone", "seen_from": 96}],
        "triggers": [*(lamp(n) for n in LAMPS), *(cask(n) for n in CASKS), bell(), dish(),
                     {"id": "trigger/lamplight", "on": {"on": "when", "condition": "condition/night-beat"}, "once": False,
                      **gate(["first-fire-lit"]), "effects": slow}]}
