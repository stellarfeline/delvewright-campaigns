"""The four endings, and how an evening ends.

An ending is a scene the party SEES (a trigger, as often as it likes) and then goes back from. The evening ends once, on
one of them: at Maren's guest list for a bad one, inside the cat's own scene for the fourth. Whatever closes the evening
leaves its own flag, and the four `campaign-complete` read those flags.

Two rules of the engine this shape rests on:
- the main line pays for its last objective with the FIRST bad ending declared, so that one must be reachable by a party
  that did nothing optional and did not lose (`BAD[0]`);
- a guest list's offer repeats its gate on its effects, because the producer table reads the offer's own gate as open."""
import town
from dsl import *

ENDINGS = {1: "slipping-away", 2: "dinner-is-served", 3: "a-chair-at-the-table", 4: "the-cats-breakfast"}
BAD = (1, 3, 2)
FINALE = "the-evening"
WAYS = ("she-found-them-fallen", "she-found-them-waiting")  # The two ways into the cat's scene.

def sees(n):
    return "seen-" + ENDINGS[n]


def closes(n):
    return "she-came" if n == 4 else "closed-on-" + ENDINGS[n]


def use_sign(id, anchor, on, needs, forbids, effects, once):
    return {"id": "trigger/" + id, "at": "anchor/" + anchor, "on": on, "once": once,
            "prop": prop("oak_sign[rotation=0,waterlogged=false]"), "answers": {"not_yet": "Not yet.", **({"done": "It is over."} if once else {})},
            **gate(needs, forbids), "effects": effects}


def bad_ending(n, anchor, on, needs, forbids=(), text="", shows=()):
    return use_sign(ENDINGS[n], anchor, on, needs, forbids,
                    [*shows, scene("endings/" + ENDINGS[n], text), *(town.night_again() if shows else ()), flag(sees(n)), put("last-seen", n), *back_to_the_fire()], False)


def back_to_the_fire():
    """A bad ending ends where the party's last fire burns."""
    return [when(carry("fire-quay", 0, 0, 2), ["quay-fire-lit"]), when(carry("fire-square", 0, 0, 2), forbids=["quay-fire-lit"])]


WIPE = {"on": "wipe"}


def on_a_fall(id, needs, forbids, effects, once=False):
    """The whole party has fallen, and stands at its last fire again."""
    return {"id": "trigger/" + id, "on": WIPE, "once": once, **gate(needs, forbids), "effects": effects}


def breakfast(way):
    """Her scene. It ends the evening itself. Two ways in: the whole party falls, or waits for the Guest to stand."""
    return [scene("cat/she-comes", "The long table again, the ropes again. Next comes the black screen. It doesn't come."),
            scene("cat/breakfast", "The sun is on the ruins, and there is a plate in front of everyone. Prrrrrr…"),
            flag(closes(4)), flag(way), flag("evening-over")]


def guest_list(id, anchor, needs):
    """The prop beside a night fire. It shows one line, for the ending the party saw last."""
    return {"id": "shop/" + id, "anchor": "anchor/" + anchor, "title": "Maren's Guest List",
            "prop": prop("oak_sign[rotation=0,waterlogged=false]"),
            "offers": [{"label": "Call it a night", **gate([*needs, sees(n)], state=[eq("last-seen", n)]),
                        "tooltip": "End the evening here.",
                        "effects": [when(flag(f), [*needs, sees(n)]) for f in (closes(n), "evening-over")]} for n in BAD]}


def branch(*seen, way=None):
    """The run that sees these endings in turn, going back to the fire each time, and closes on the last."""
    return {"id": "branch/" + (way or "-then-".join(ENDINGS[n] for n in seen)), "leads_to": "ending/" + ENDINGS[seen[-1]],
            "flags": ["flag/" + sees(n) for n in seen if n != 4] + ["flag/" + closes(seen[-1])] + (["flag/" + way] if way else [])}


def branch_points():
    return [{"id": "branch-point/how-the-evening-ends", "opens_at": "quest/" + FINALE,
             "forks_on": ["flag/" + sees(n) for n in BAD] + ["flag/" + closes(n) for n in ENDINGS]
             + ["flag/" + w for w in WAYS],
             "branches": [branch(1), branch(1, 3), branch(1, 2), *(branch(1, 4, way=w) for w in WAYS)]}]


def part():
    return {
        "quests": [quest(FINALE, 3, "End the evening, on whichever ending the party stops at.", [
            task("when", "call-it-a-night", "quay", "Call it a night", "At a fire.", condition="condition/evening-over",
                 look={"announcement": "hidden"}, told=beat("survives", "The evening is over."))],
            "the-turn", ["the-turn", "the-guest"], opens=beat("opens", "The night has no end but the party's own."),
            done=[when({"type": "campaign-complete", "ending": "ending/" + slug,
                        "happening": beat("survives", "The evening ended on: " + slug.replace("-", " ") + ".")}, [closes(n)])
                  for n, slug in ENDINGS.items()])],
        "state": [{"id": "state/last-seen", "scope": "party", "initial": 0, "note": "The bad ending seen last."}],
        "conditions": [{"id": "condition/evening-over", "subject": "party", "test": [flag_set("evening-over")]}],
        "triggers": [
            bad_ending(1, "boat", {"on": "use"}, ["guest-felled"],
                       text="At dawn a boat comes the other way, full of people singing.", shows=town.dawn()),
            bad_ending(3, "chair-1", {"on": "use"}, ["guest-felled"],
                       text="A year later, the quay, a fine day. \"Perfect timing, we're short of hands!\"", shows=town.later_year()),
            on_a_fall(ENDINGS[2], ["first-fire-lit"], ["cat-hair"], [
                scene("endings/" + ENDINGS[2], "The long table again. Maren straightens your collar, and the mouth opens."),
                flag(sees(2)), put("last-seen", 2), *back_to_the_fire()]),
            on_a_fall("she-comes-to-the-fallen", ["cat-hair"], (), breakfast(WAYS[0]), True),
            use_sign("she-comes-to-the-waiting", "chair-4", {"on": "use"}, ["cat-hair"], (), breakfast(WAYS[1]), True)]}
