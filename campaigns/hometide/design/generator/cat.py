"""The cat. Nothing announces her line, points at it, or remarks on its absence: every objective here is hidden, has no
title and leaves only flags. What finishes it is `cat-hair`, which only her own scene and the wipe's ending read."""
from dsl import *

LINES = ["Prrrrrr…",
         "Don't. The cat is having a nap.",
         "Prrrrrr. (One eye opens a crack, to see if you have gone.)",
         "There are cows over there. Bother a cow. Cows can't talk. It is the best thing about them.",
         "…Still here.",
         "(She turns round and sits with her back to you. Her tail hits the ground, once.)",
         "That's seven. Most people stop at two.",
         "Have you nothing to do, or only nothing in your hands?"]
NINTH = ("Kelda. That's the cat's name. Remember it or don't. That bedsheet is in the cat's sun. Take it down. "
         "Don't come back after.")
BY_DAY = dict(forbids=["feast-begun"])  # Her line starts by day or not at all.
CAT = ("a large grey cat", "a warm place and no conversation", "short, in the third person")
SPOT = at("cat-spot")


def hidden(type, id, where, needs=(), forbids=(), **own):
    return task(type, id, where, look=HIDDEN, needs=needs, forbids=forbids, **own)


def nudge(id, where, anchor, block, not_yet, done, needs=(), forbids=()):
    return hidden("interact", id, where, needs, forbids, anchor="anchor/" + anchor, prop=prop(block),
                  answers={"not_yet": not_yet, "done": done})


def part():
    n = len(LINES)
    nap = [hidden("talk-to", "purr-%d" % (i + 1), "pond", npc="npc/cat", **BY_DAY) for i in range(n)]
    walk_away = "Walk away."
    return {
        "quests": [
            quest("the-cats-nap", 1, "Bother a sleeping cat until she wakes up properly.", nap, "ashore", optional=True,
                  after_each={"purr-%d" % i: [flag("cat-%d" % i)] for i in range(1, n)},
                  done=[leave("cat"), spawn("kelda")]),
            quest("the-cats-sun", 1, "Hear the cat's name, and take down the sheet in her sun before supper.", [
                hidden("talk-to", "kelda", "pond", npc="npc/kelda", **BY_DAY),
                nudge("take-the-sheet", "pond", "cat-dish-1", "white_wool", "A bedsheet, drying.", "An empty line.", **BY_DAY)],
                "the-cats-nap", optional=True, done=[flag("sheet-down")]),
            # By day or by night, in the same places.
            quest("the-cats-wants", 1, "Three fish that are not fish, and a door three times.", [
                *(nudge("fish-%d" % i, "pond", "cat-dish-%d" % (i + 1), "decorated_pot", "A cat's dish.", "It fell.")
                  for i in (1, 2, 3)),
                # DOOR_THREE_TIMES: one press stands for three. Three objectives on one door are refused (DW0878: their click
                # boxes coincide), so the three openings are to be counted from the door's own `open` state.
                nudge("the-door", "apothecary", "still-room", "oak_trapdoor", "A door.", "The cat was only looking.")],
                "the-cats-sun", optional=True, done=[flag("cat-wants-done")]),
            quest("the-cats-night", 2, "The blanket, the dish that is not it, and her place at the last fire.", [
                nudge("spread-the-blanket", "castle", "stop-courtyard", "red_carpet", "A slab in the moonlight.",
                      "It is quite flat.", ["the-town-is-a-ruin"]),
                hidden("talk-to", "hungry", "pond", ["the-town-is-a-ruin"], npc="npc/kelda"),
                nudge("bring-a-dish", "pond", "cat-dish-5", "decorated_pot", "A cat's dish.",
                      "Not that. The cat is waiting for the main course.", ["the-town-is-a-ruin"]),
                hidden("reach-anchor", "her-place", "quay", ["quay-fire-lit"], anchor="anchor/node-quay", radius=6)],
                "the-cats-wants", ["the-cats-wants", "the-rush"], optional=True,
                done=[scene("cat/cat-hair", "\"So you know. The cat helps nobody.\""), flag("cat-hair")])],
        "people": [
            person("cat", "Cat", SPOT, CAT, {
                "ashore": [stands(SPOT, "asleep in the sun", ["Prrrrrr…"])],
                # NIGHT_PURR: once supper is served she should only purr, whatever line she had reached. A row of barks
                # behind `feast-begun` says so and is refused (DW0858): the check does not read that these objectives
                # close with the day. Until it does, she repeats the line she had reached; the first is a purr.
                "the-cats-nap": [stands(SPOT, "asleep in the sun", "cat-%d" % (i + 1), ["cat-%d" % i] if i else [],
                                        ["cat-%d" % (i + 1)] if i < n - 1 else []) for i in range(n)],
                "the-cats-sun": GONE}, entity="minecraft:cat"),
            person("kelda", "Kelda", SPOT, CAT, {
                "the-cats-sun": [stands(SPOT, "awake, and put out about a bedsheet", "kelda-name")],  # NIGHT_PURR
                "the-cats-wants": [stands(SPOT, "waiting for a fish", "kelda-wants")],
                "the-cats-night": [stands(SPOT, "by the ruined pond, hungry", "kelda-hungry")]},
                entity="minecraft:cat", later=True)],
        "dialogues": [
            talk("cat", *(node("cat-%d" % (i + 1), line, option(walk_away, "purr-%d" % (i + 1)))
                          for i, line in enumerate(LINES))),
            talk("kelda", node("kelda-name", NINTH, option(walk_away, "kelda")),
                 node("kelda-wants", "Never mind. The cat will wait.", option(walk_away)),
                 node("kelda-hungry", "Hungry.", option(walk_away, "hungry")))]}
