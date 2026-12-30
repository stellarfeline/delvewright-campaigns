"""The words the campaign's documents are written in, shared by every part."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
CAMPAIGN = os.path.dirname(os.path.dirname(HERE))
REPO = os.path.dirname(os.path.dirname(CAMPAIGN))
PREFABS = os.path.join(REPO, "prefabs")
NAME = "hometide"
DSL = "0.96.0"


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


def card(title, under=" "):
    """A title card. A subtitle is said with a blank title over it, so the title comes after it."""
    return [say(under, "subtitle"), say(title, "title")]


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


# --- a package's part of the campaign -----------------------------------------
# Every module below `make.py` answers `part()`: the quests, bodies and devices
# it owns. `make.py` lays the parts end to end; no two modules write one thing.

ACTS = {"talk-to": "talk", "interact": "use", "reach-anchor": "reach", "collect": "take", "kill": "kill"}
SHOWN, HIDDEN = {}, {"announcement": "hidden", "compass": "hidden"}


def task(type, id, node, title=None, hint=None, told=None, look=SHOWN, needs=(), forbids=(), state=(), **own):
    """An objective, at the place `node` of the site. `told` is its line in the story's own account."""
    o = {"type": type, "id": "obj/" + id, "_node": node, **look, **own, **gate(needs, forbids, state)}
    if title:
        o["title"] = title
    if hint:
        o["hint"] = hint
    if told:
        o["happening"] = told
    return o


def quest(id, act, goal, tasks, armed=None, needs=(), optional=False, opens=None, after_each=None, done=()):
    """A quest. `armed` is the quest whose end starts it; `needs` is everything that comes before it."""
    needs = list(needs) or ([armed] if armed else [])
    acts = [ACTS[t["type"]] for t in tasks if t["type"] in ACTS]
    q = {"id": "quest/" + id, "trigger": after(armed), "cast": {}, "objectives": tasks, "on_complete": list(done)}
    if opens:
        q["happening"] = opens
    if after_each:
        q["on_objective_complete"] = {"obj/" + k: v for k, v in after_each.items()}
    return {"quest": q, "plan": {"id": "quest/" + id, "act": act, "area": "area/site", "mandatory": not optional,
                                 "depends_on": ["quest/" + n for n in needs], "goal": goal,
                                 "activity": list(dict.fromkeys(acts)), "npcs": []}}


def bonfire(anchor):
    return {"type": "bonfire", "anchor": "anchor/" + anchor, "prop": prop("campfire[facing=north,lit=false,signal_fire=false,waterlogged=false]"),
            "answers": {"not_yet": "Cold ashes. It is not lit."}}


def at(anchor, *offset):
    return {"anchor": "anchor/" + anchor, "offset": list(offset)} if offset else "anchor/" + anchor


def stands(where, doing, dialogue, needs=(), forbids=()):
    """Where a body is while these flags stand so: a row of the cast ledger. `dialogue` is a node, or its barks."""
    talk = {"barks": dialogue} if isinstance(dialogue, list) else "dlg/" + dialogue
    return {"at": where, "doing": doing, "dialogue": talk, **gate(needs, forbids)}


GONE, HERE = "offstage", "here"  # It has left; it has come, and says nothing new.


def as_it_was(person):
    """The row of a quest that has no business with this body: it stands where it stood, and answers as it did."""
    n = person["npc"]
    where = person["stays"] or {"anchor": n["anchor"], **({"offset": n["offset"]} if "offset" in n else {})}
    return {"at": where, "doing": "unchanged", "dialogue": "unchanged"}


def person(id, name, where, persona, scenes, texture=None, model="wide", entity="minecraft:villager", later=False, stays=None):
    """A body the story names. `scenes`: the quests whose opening changes where it is or what it says, each with its
    rows of the cast ledger, or `GONE`; every other quest leaves it as it was. `later`: absent until it is spawned; `stays`: where it then walks to and stands."""
    spot = where if isinstance(where, dict) else {"anchor": where}
    archetype, motivation, speech = persona
    n = {"id": "npc/" + id, "name": name, "area": "area/site", "base_entity": entity, "role": "flavor", **spot,
         "persona": {"archetype": archetype, "motivation": motivation, "speech_style": speech}}
    if texture:
        n["skin"] = {"model": model, "texture_id": texture}
    if later:
        n["deferred"] = True
    return {"npc": n, "scenes": scenes, "here": not later, "stays": stays}


def spawn(id):
    return {"type": "spawn-npc", "npc": "npc/" + id}


def leave(id):
    return {"type": "despawn-npc", "npc": "npc/" + id}


def walks(id, to, *arrives, speed=0.13):
    return {"type": "move-npc", "npc": "npc/" + id, "to": to if isinstance(to, dict) else {"anchor": to}, "speed": speed, "on_arrive": list(arrives)}


def node(id, text, *options):
    return {"id": "dlg/" + id, "text": text, "options": list(options)}


def option(label, completes=None, tooltip=None, next=None):
    o = {"label": label}
    if completes:
        o["effects"] = [{"type": "complete-objective", "objective": "obj/" + completes}]
    if tooltip:
        o["tooltip"] = tooltip
    if next:
        o["next"] = "dlg/" + next
    return o


def confirm(id, question, yes, no):
    """What the game asks everybody present before a choice that closes something for good (`asked`)."""
    return {"id": "confirm/" + id, "question": question, "yes": yes, "no": no}


def asked(act, id):
    """The act, done once everybody has said yes to it."""
    return dict(act, confirm="confirm/" + id)


def gated(row, needs=(), forbids=(), state=()):
    """A row of a list the player chooses from, offered only while these stand so."""
    return dict(row, **gate(needs, forbids, state))


def talk(npc, *nodes):
    return {"npc": "npc/" + npc, "root": nodes[0]["id"], "nodes": list(nodes)}
