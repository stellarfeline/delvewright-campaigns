"""The words the campaign's documents are written in, shared by every part."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
CAMPAIGN = os.path.dirname(os.path.dirname(HERE))
REPO = os.path.dirname(os.path.dirname(CAMPAIGN))
PREFABS = os.path.join(REPO, "prefabs")
NAME = "hometide"
DSL = "0.94.0"


def save(name, stage, content):
    with open(os.path.join(CAMPAIGN, name), "w") as f:
        json.dump({"campaign_id": NAME, "content": content, "dsl_version": DSL, "stage": stage}, f, indent=2,
                  sort_keys=True, ensure_ascii=False)
        f.write("\n")


def beat(verb, text, subject=None):
    h = {"verb": verb, "text": text}
    return dict(h, subject=subject) if subject else h


def when(effect, needs=(), forbids=(), state=()):
    """The effect, behind a gate."""
    g = {}
    if needs:
        g["requires_flags"] = ["flag/" + f for f in needs]
    if forbids:
        g["forbids_flags"] = ["flag/" + f for f in forbids]
    if state:
        g["requires_state"] = list(state)
    return dict(effect, when=g)


def gate(needs=(), forbids=(), state=()):
    return when({}, needs, forbids, state)["when"]


def eq(state, v):
    return {"op": "equals", "state": "state/" + state, "value": v}


def flag(name):
    return {"type": "set-flag", "flag": "flag/" + name}


def put(state, v):
    return {"type": "set-state", "state": "state/" + state, "value": v}


def say(text, style="chat"):
    return {"type": "narrate", "style": style, "text": text}


def carry(to, *offset):
    mark = {"anchor": "anchor/" + to}
    if offset:
        mark["offset"] = list(offset)
    return {"type": "teleport", "from": "party", "to": mark}


def prop(block):
    return {"block": "minecraft:" + block}


def flag_set(name):
    """A condition's clause: the flag is set."""
    return "if score {{score:flag/%s}} matches 1" % name


def after(quest):
    return {"type": "quest-complete", "quest": "quest/" + quest} if quest else {"type": "campaign-start"}
