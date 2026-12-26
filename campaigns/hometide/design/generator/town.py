"""The town in its two states, as effects the story calls. The town itself is built by `site_plan.py`.

Placeholders: the ruin, the tide and the light of the night belong to the package that builds the town twice."""
import site_plan
from dsl import scene


def falls_down():
    """The pretty town peels away. Sets `the-town-is-a-ruin`, the flag every night beat stands behind."""
    return [scene("town/ruin", "The pretty town peels away and leaves a ruin."), *site_plan.hatches_open()]


def tide_out():
    return [scene("town/tide-out", "The harbour lies empty, down to the mud.")]


def tide_in():
    return [scene("town/tide-in", "The water rushes back, and the boat floats.")]
