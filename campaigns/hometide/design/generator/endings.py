"""The four endings, and how an evening ends.

An ending is a scene the party SEES (a trigger, as often as it likes) and then goes back from. The evening ends once, on
one of them: at Maren's guest list for a bad one, inside the cat's own scene for the fourth. Whatever closes the evening
leaves its own flag, and the four `campaign-complete` read those flags.

Two rules of the engine this shape rests on:
- the main line pays for its last objective with the FIRST bad ending declared, so that one must be reachable by a party
  that did nothing optional and did not lose (`BAD[0]`);
- a guest list's offer repeats its gate on its effects, because the producer table reads the offer's own gate as open."""
import devices
import scenes
import sets
import tells
import town
from acts import *
from dsl import *

S = "ht_night"  # the night's own objective (devices.py)

ENDINGS = {1: "slipping-away", 2: "dinner-is-served", 3: "a-chair-at-the-table", 4: "the-cats-breakfast"}
TITLES = {1: "Slipping Away", 2: "Dinner Is Served", 3: "A Chair at the Table"}
BAD = (1, 3, 2)
FINALE = "the-evening"  # its one task is told once the choice is there (`may-end`): when Maren has offered it, or as the evening ends
WAYS = ("she-found-them-fallen", "she-found-them-waiting")  # The two ways into the cat's scene.

def sees(n):
    return "seen-" + ENDINGS[n]


def closes(n):
    return "she-came" if n == 4 else "closed-on-" + ENDINGS[n]


def use_sign(id, anchor, on, needs, forbids, effects, once):
    return {"id": "trigger/" + id, "at": "anchor/" + anchor, "on": on, "once": once,
            "prop": prop("oak_sign[rotation=0,waterlogged=false]"), "answers": {"not_yet": "Not yet.", **({"done": "It is over."} if once else {})},
            **gate(needs, forbids), "effects": effects}


def shown(n, fires, whole, short, way=""):
    """The whole of it the first time, and after that the short of it: two triggers on one act. Either ends with `after(n)`."""
    needs, forbids = fires.pop("needs"), fires.pop("forbids")
    return [{"id": "trigger/" + ENDINGS[n] + way + tag, "once": False, **fires, **gate([*needs, *seen], [*forbids, *unseen]), "effects": e}
            for tag, seen, unseen, e in (("", [], [sees(n)], whole), ("-again", [sees(n)], [], short))]


def after(n):
    """What the end of a showing leaves: it is seen, and the party stands at its last fire in the same night, with what the
    day set up ready again. A party that was lost has had that already, from its fall (`ready-again`)."""
    return [*town.night_again(), flag(sees(n)), put("last-seen", n), *(devices.restored() if n != 2 else []), run("night/guest/lies"), *back_to_the_fire()]


def back_to_the_fire():
    """A bad ending ends at the party's last fire: the quay's, once it burns. Before that only a fall leads here, and the scene lets
    everybody go where they came back, at the fire they rested at."""
    return [when(carry("fire-quay", 0, 0, 2), ["quay-fire-lit"]),
            say("The evening can end on that, or another way. To stop here, take Maren's guest list by this fire.")]


WIPE = {"on": "wipe"}
LOST = {"on": "when", "condition": "condition/lost-to-the-guest"}  # Beaten one after another, and each up again before the last fell.


def on_a_fall(id, needs, forbids, effects, once=False):
    """The whole party has fallen, and stands at its last fire again."""
    return {"id": "trigger/" + id, "on": WIPE, "once": once, **gate(needs, forbids), "effects": effects}


def complete(n):
    return {"type": "campaign-complete", "ending": "ending/" + ENDINGS[n],
            "happening": beat("survives", "The evening ended on: " + ENDINGS[n].replace("-", " ") + ".")}


def call_it(n, needs):
    """What `Call it a night` does. Dinner Is Served was short of its last scene since the first time: it plays here."""
    ends = [flag(closes(n)), flag("may-end"), flag("evening-over")]
    return [when(e, [*needs, sees(n)]) for e in (scenes.the_stone("last", [*town.night_again(), *ends]) if n == 2 else ends)]


def guest_list(id, anchor, needs):
    """The prop beside a night fire. It shows one line, for the ending the party saw last; before any, whose list it is."""
    return {"id": "shop/" + id, "anchor": "anchor/" + anchor, "title": "Maren's Guest List",
            "prop": prop("oak_sign[rotation=0,waterlogged=false]"),
            "offers": [{"label": "Call it a night", "confirm": "confirm/call-it-a-night", **gate([*needs, sees(n)], state=[eq("last-seen", n)]),
                        "tooltip": "The evening ends here, on \"%s\". To play on, put the list down." % TITLES[n],
                        "effects": call_it(n, needs)} for n in BAD]}


def branch(*seen, way=None):
    """The run that sees these endings in turn, going back to the fire each time, and closes on the last."""
    flags = [sees(n) for n in seen if n != 4] + [closes(seen[-1])] + ([way] if way else [])
    return {"id": "branch/" + (way or "-then-".join(ENDINGS[n] for n in seen)), "leads_to": "ending/" + ENDINGS[seen[-1]],
            "flags": ["flag/" + f for f in flags]}


def branch_points():
    return [{"id": "branch-point/how-the-evening-ends", "opens_at": "quest/" + FINALE,
             "forks_on": ["flag/" + f for f in (*(sees(n) for n in BAD), *(closes(n) for n in ENDINGS), *WAYS)],
             "branches": [branch(1), branch(1, 3), branch(1, 2), *(branch(1, 4, way=w) for w in WAYS)]}]


# --- who is where ---------------------------------------------------------------------------------

FAR = 4000


def everyone_in(lo, hi):
    """The whole party stands in the box, given by its low and high corner: somebody is in it, and nobody anywhere else."""
    def slab(k, a, b):
        c = [(-FAR, FAR), (-60, 320), (-FAR, FAR)]
        c[k] = (a, b)
        return "unless entity @a[gamemode=!spectator,%s]" % ",".join(
            "%s=%g,d%s=%g" % (n, a, n, round(b - a - 1, 3)) for n, (a, b) in zip("xyz", c))
    mine = ",".join("%s=%g,d%s=%g" % (n, a, n, round(b - a - 1, 3)) for n, a, b in zip("xyz", lo, hi))
    return ["if entity @a[gamemode=!spectator,%s]" % mine] + [
        slab(k, *side) for k in range(3) for side in (((-FAR, -60, -FAR)[k], lo[k]), (hi[k], (FAR, 320, FAR)[k]))]


# A box holds the whole body, not its middle: it reaches as far as a body at the very edge of the last chair; the height
# keeps out who only stands beside them.
CHOICE = {  # condition: (where, the anchor the play goes to, what it says when they are all there; who is close by, and what they are told)
    "aboard": (everyone_in((115.6, 62.8, 483.0), (121.4, 68, 496.6)), "boat", "Everybody is aboard.",
               "x=114,y=62,z=481,dx=9,dy=5,dz=17", "The boat leaves when everybody is aboard."),
    "in-the-chairs": (everyone_in((104.3, 64.3, 459.4), (109.7, 68, 461.8)), "chair-seat", "Everybody has a chair.",
                      "x=103,y=63,z=457,dx=8,dy=4,dz=7", "One chair each. Step up onto one, all of you.")}
SURE = 3  # seconds the whole party stays there before it counts


def counted():
    """Once a second while the Guest lies in the harbour: for how long the whole party has been aboard, or in the chairs."""
    out = []
    for c, (test, _, words, near, how) in CHOICE.items():
        here = "execute %s run " % " ".join(test)
        out += ["scoreboard players set there %s 0" % S, here + "scoreboard players set there %s 1" % S,
                "execute if score there %s matches 1 run scoreboard players add %s %s 1" % (S, c, S),
                "execute unless score there %s matches 1 run scoreboard players set %s %s 0" % (S, c, S),
                "execute unless score there %s matches 1 if entity @a[gamemode=adventure,%s] run %s" % (S, near, tells.cue(c + "-waits", how)),
                "execute if score %s %s matches 1 run %s" % (c, S, tells.cue(c, words))]
    return out


def chosen(where):
    """The whole party has gone and stood there, and nobody has changed their mind."""
    return {"on": {"on": "when", "condition": "condition/" + where}, "needs": ["guest-felled", "tide-is-in"], "forbids": []}


def slipping_away():
    return shown(1, asked(chosen("aboard"), "cast-off"), scenes.slipping_away("whole", after(1)), scenes.slipping_away("short", after(1)))


def a_chair():
    """A year later the party stands on the quay itself. The only thing to do there is to greet the first of the new guests,
    and there is one thing to say. After the first time it is said in a shot."""
    lands = [carry("later-stand"), say("Go and say hello.", "actionbar"), flag(sees(3)), run("day/end/greets")]
    return shown(3, asked(chosen("in-the-chairs"), "stay"), [*town.later_year(), flag("took-a-chair"), put("year-later", 1), *scenes.the_quay("whole", lands)],
                 [*town.later_year(), *scenes.the_quay("short", after(3))])


def newcomer():
    """The one box that opens on next year's quay, and the one thing to say in it. A list with one line, and not a talk with a
    body of the story's: a talk can only set a flag, and a flag only a later body can set closes two of the branches."""
    def now(e):  # and whatever it already waits on
        g = e.get("when", {})
        return dict(e, when={**g, "requires_flags": ["flag/took-a-chair", *g.get("requires_flags", [])],
                             "requires_state": [eq("year-later", 1), *g.get("requires_state", [])]})

    return {"id": "shop/newcomer", "anchor": "anchor/later-guest", "title": scenes.ASKS,
            "prop": prop("barrier[waterlogged=false]"),  # nothing is seen but her, who stands in it
            "offers": [{"label": "Perfect timing, we're short of hands!", **gate(["took-a-chair"], state=[eq("year-later", 1)]),
                        "tooltip": "The words are out before you know it.", "effects": [now(e) for e in (
                            run("day/end/gone"), say(" ", "title"), say("A Chair at the Table", "subtitle"), *(e for e in after(3) if e != flag(sees(3))), put("year-later", 0))]}]}


def part():
    scenes.functions()
    return {
        "quests": [quest(FINALE, 3, "End the evening.", [
            task("when", "call-it-a-night", "quay", "Decide how the evening ends", "Three ways: board the boat, take the chairs on the quay, or do nothing until it gets up.",
                 condition="condition/evening-over",
                 where=[{"when": gate(state=[eq("year-later", 1)]), "anchor": "anchor/later-guest"}, {"anchor": "anchor/guest-stand"}], needs=["may-end"], told=beat("survives", "The evening is over."))],
            "the-turn", ["the-turn", "the-guest"], opens=beat("opens", "The night has no end but the party's own."),
            done=[when(complete(n), [closes(n)]) for n in BAD])],
        "shops": [newcomer()],
        "confirms": [confirm("call-it-a-night", "Is this where the evening ends?", "Call it a night", "Not yet."),
                     confirm("cast-off", "Is everybody ready to cast off?", "Cast off.", "Not yet."),
                     confirm("stay", "Is everybody staying?", "We're staying.", "Not yet.")],
        "actors": scenes.actors(),
        "assemblies": scenes.assemblies(),
        "state": [{"id": "state/last-seen", "scope": "party", "initial": 0, "note": "The bad ending seen last."},
                  {"id": "state/year-later", "scope": "party", "initial": 0, "note": "1 while the party stands on next year's quay."}],
        "conditions": [{"id": "condition/evening-over", "subject": "party", "test": [flag_set("evening-over")]},
                       {"id": "condition/off-the-later-quay", "subject": "player", "test": [
                           "if score {{score:state/year-later}} matches 1", "if entity @s[gamemode=adventure]",
                           "unless entity @s[%s]" % sets.within()],
                           "note": "The quay is closed by a rail and by the sea. This is for a body that swims right out of the set."},
                       *({"id": "condition/" + c, "subject": "party", "test": ["if score lying %s matches 1" % S, "if score %s %s matches %d.." % (c, S, SURE)],
                          "note": "content/function/night/guest/breathes counts it, a second at a time."} for c in CHOICE)],
        "plays": [{"id": "play/" + c, "given": gate(["guest-felled", "tide-is-in"], state=[eq("guest", 4)]), "steps": [{"do": "go", "to": "anchor/" + a}],
                   "then": {"condition": "condition/" + c}, "within": 120} for c, (_, a, *_) in CHOICE.items()]
        + [{"id": "play/the-guest-stands-again", "given": gate(["guest-felled", "tide-is-in"], state=[eq("guest", 4)]),
            "steps": [{"do": "go", "to": "anchor/list-quay"}, {"do": "wait", "ticks": 2000}], "then": {"condition": "condition/guest-rises"}, "within": 700,
            "note": "Nobody chooses anything for two minutes, and all of them run inside this play: they are counted from the moment the Guest lies down. The condition holds for a moment only: the Guest is up."}],
        "triggers": [
            *slipping_away(), *a_chair(),
            {"id": "trigger/off-the-later-quay", "on": {"on": "when", "condition": "condition/off-the-later-quay"}, "once": False, "effects": [carry("later-stand")]},
            *(t for way, on in (("", WIPE), ("-one-by-one", LOST)) for t in shown(2, {"on": on, "needs": ["first-fire-lit"], "forbids": ["cat-hair"]},
              scenes.the_table("whole", scenes.the_stone("first", after(2))), scenes.the_table("short", after(2)), way)),
            # A party that never rested comes back to a fire that only remembers where it stands: what a rest sets up is set up here.
            on_a_fall("ready-again", ["first-fire-lit"], (), devices.restored()),
            {"id": "trigger/ready-again-one-by-one", "on": LOST, "once": False, "effects": devices.restored()}]}
