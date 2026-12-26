"""The town in its two states, as effects the story calls. The town itself is built by `site_plan.py`.

Placeholders: the ruin, the tide and the light of the night belong to the package that builds the town twice."""
import site_plan
from dsl import carry, gate, prop, scene


def falls_down():
    """The pretty town peels away. Sets `the-town-is-a-ruin`, the flag every night beat stands behind."""
    return [scene("town/ruin", "The pretty town peels away and leaves a ruin."), *site_plan.hatches_open()]


def tide_out():
    return [scene("town/tide-out", "The harbour lies empty, down to the mud.")]


def tide_in():
    return [scene("town/tide-in", "The water rushes back, and the boat floats.")]


def part():
    """OUT_OF_THE_VAULT: whoever walks into the castle's vault once its hatch has fallen in cannot walk out again
    (DW0921). Until the night town gives it a stair or a wall, a crate at the bottom puts them back in the yard."""
    return {"triggers": [{
        "id": "trigger/out-of-the-vault", "at": "anchor/node-castle-vault", "on": {"on": "use"}, "once": False,
        "prop": prop("barrel"), "answers": {"not_yet": "A crate."}, **gate([site_plan.RUINED]),
        "effects": [dict(carry("stop-courtyard"), **{"from": {"anchor": "anchor/node-castle-vault", "extent": [3, 2, 3]}})]}]}
