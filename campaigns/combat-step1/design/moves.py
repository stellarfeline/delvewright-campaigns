"""The player's actions as data, in the shape the fight's design gives them: phases, cost, motion, hit, windows, cancels, look and sound. Nothing here is a
function: `fight.py` turns whatever stands in ACTIONS into functions. Ticks count from 1, the first tick of the action; 0 is the click itself."""
import combat_numbers as N

WEIGHTS = getattr(N, "WEIGHTS", {"heavy": N.HEAVY, "light": 1})     # what a level leaves out of its numbers it does without
STYLES = getattr(N, "STYLES", ("thrown", "burst", "leap"))
ACTIONS = {}


def action(name, **what):
    ACTIONS[name] = {"id": len(ACTIONS) + 1, "name": name, **what}


def blows():
    for way, table in N.BLOWS.items():
        for weight, w in WEIGHTS.items():
            for place, other in (("first", "second"), ("second", "first")):
                p = table[place][w]
                end = p["wind"] + p["cut"] - 1 + p["rest"]
                action("blow_%s_%s_%s" % (place, way.lower(), weight), kind="blow", chain=place, when={"blow": way, "weight": w},
                       startup=p["wind"], active=p["cut"], recovery=p["rest"], cost={"stamina": N.BLOW_COST[place]},
                       shape={"kind": "arc", "degrees": N.BLOW_WIDE, "reach": N.BLOW_REACH, "slant": N.BLOW_SLANT, "from": "right" if place == "first" else "left", "high": N.BLOW_HIGH, "thick": N.BLOW_THICK},
                       hit={"damage": N.BLOW_DAMAGE[place], "reaction": "recoil", "stop": N.BLOW_STOP, **({"tips": N.BLOW_TIPS[place]} if hasattr(N, "BLOW_TIPS") else {})},
                       cancels=[{"into": "blow", "from": end - p["next"] + 1}, {"into": "roll", "from": end - p["away"] + 1}],
                       sound={"active": ("entity.player.attack.sweep", 0.8, 1.05 if place == "first" else 1.2)})


def rolls():
    for weight, w in WEIGHTS.items():
        for name, p, cost in (("roll", N.ROLLS[w], N.ROLL_COST), ("step_back", N.STEP_BACK[w], N.STEP_BACK_COST)):
            for style in STYLES:
                if name == "step_back" and style == "burst":
                    continue   # nobody holds a direction, so there is no speed of one's own to make more of: the step back is thrown instead
                motion = [{"at": 1, "impulse": (p["throw"], p["hop"]) if style == "thrown" else N.LEAPS[name][w], "along": "held"}] if style != "burst" else [{"at": 1, "until": 1 + N.BURSTS[w]["lasts"], "speed": N.BURSTS[w]["speed"]}]
                action("%s_%s_%s" % (name, style, weight), kind="roll", form=name, when={"style": style, "weight": w},
                       startup=0, active=0, recovery=p["whole"], cost={"stamina": cost}, motion=motion, windows={"invulnerable": p["safe"]},
                       cancels=[{"into": "blow", "from": p["whole"] - p["next"] + 1}],
                       duck=(N.ROLL_DUCK if name == "roll" else 1, 1, max(3, p["whole"] - 4)), sound={"start": ("entity.breeze.slide" if name == "roll" else "entity.goat.step", 0.5, 1.5)})


def reactions():
    for name, ticks in getattr(N, "STAGGER", {}).items():
        action("stagger_" + name, kind="reaction", startup=0, active=0, recovery=ticks, cost={}, motion=[{"at": 0, "until": ticks, "speed": N.STAGGER_SPEED}], cancels=[], steady=N.STEADY, nod=N.STAGGER_NOD,
               sound={"start": ("entity.player.attack.knockback", 1, 0.7)})
    if hasattr(N, "REEL_AT_MOST"):     # where he who strikes says how long it lasts and what it does, and ends it
        action("reel", kind="reaction", startup=0, active=0, recovery=N.REEL_AT_MOST, cost={}, cancels=[], sound={})


def heavy_blow():
    p, end = N.BIG, N.BIG["wind"] + N.BIG["cut"] - 1 + N.BIG["rest"]
    action("big", kind="blow", chain="big", when={}, startup=p["wind"], active=p["cut"], recovery=p["rest"], cost={"stamina": p["cost"]},
           shape={"kind": "arc", "degrees": p["wide"], "reach": p["reach"], "slant": p["slant"], "from": "right", "high": p["high"], "thick": N.BLOW_THICK, "picture": "big"},
           hit={"damage": p["damage"], "tips": p["tips"], "stop": p["stop"]},
           motion=[{"at": 1, "until": p["wind"], "speed": p["slow"]}, {"at": p["lunge_at"], "impulse": p["lunge"], "along": "look", "if": "ran"}], hard=p["hard"],
           cancels=[{"into": "blow", "from": end - p["next"] + 1}, {"into": "roll", "from": end - p["away"] + 1}],
           sound={"start": ("item.armor.equip_chain", 0.9, 0.8), "active": ("entity.player.attack.sweep", 1.1, 0.6)})


blows()
if hasattr(N, "BIG"):
    heavy_blow()
rolls()
reactions()

# what strikes the player: the same shape of a hit
HITS = {"sweep": {"damage": N.SWEEP_DAMAGE, "reaction": "stagger_sweep", "push": N.PUSH["sweep"], "along": -60},
        "overhead": {"damage": N.OVERHEAD_DAMAGE, "reaction": "stagger_overhead", "push": N.PUSH["overhead"], "along": 0}} if hasattr(N, "SWEEP_DAMAGE") else {}


def last(a):
    """The action's last tick: the fighter is free on the tick after it."""
    return max(0, a["startup"] + a["active"] - 1) + a["recovery"]
