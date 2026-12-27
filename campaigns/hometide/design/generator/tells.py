"""What this campaign's own functions say to the party. A line written inside a function is out of a translator's reach, so
a function only gives the cue (`cue`), and a trigger that waits on it says the line (`part`): declared text, in the player's
own language. This part comes last: every module has given its cues by then."""
import os
import shutil

from dsl import *

S = "ht_tell"
FUNCTIONS = os.path.join(CAMPAIGN, "content", "function", "tell")
HELD = 3  # ticks a cue stands: a condition is read once a tick
TELLS = {}


def cue(id, text, near=None, reach=0):
    """The command that has this line said along the bottom of the screen, to the whole party or to who is within `reach`
    of the point `near`. Said again whenever it is cued again."""
    assert TELLS.setdefault(id, (text, near, reach)) == (text, near, reach), id
    return "function {{own:tell/%s}}" % id.replace("-", "_")


def write(name, *lines):
    os.makedirs(FUNCTIONS, exist_ok=True)
    with open(os.path.join(FUNCTIONS, name + ".mcfunction"), "w") as f:
        f.write("\n".join(lines) + "\n")


def part():
    shutil.rmtree(FUNCTIONS, ignore_errors=True)
    conditions, triggers = [], []
    for id, (text, near, reach) in TELLS.items():
        name = id.replace("-", "_")
        write(name, "# " + text, "scoreboard objectives add %s dummy" % S, "scoreboard players set %s %s 1" % (id, S),
              "schedule function {{own:tell/%s_said}} %dt" % (name, HELD))
        write(name + "_said", "scoreboard players set %s %s 0" % (id, S))
        by = ["if entity @s[x=%d,y=%d,z=%d,distance=..%d]" % (*near, reach)] if near else []
        conditions.append({"id": "condition/tell-" + id, "subject": "player" if near else "party", "test": ["if score %s %s matches 1" % (id, S), *by],
                           "note": "Cued by content/function/tell/%s." % name})
        triggers.append({"id": "trigger/tell-" + id, "on": {"on": "when", "condition": "condition/tell-" + id}, "once": False,
                         **({"audience": "presser"} if near else {}), "effects": [say(text, "actionbar")]})
    return {"conditions": conditions, "triggers": triggers}
