"""The town in its two states, as effects the story calls. What each state is built of is worked out by `make_town.py`
(`dress.py` the day's own work, `ruin.py` the drowned town, `tide.py` the harbour) and laid by `site_plan.py`."""
import bunting
import site_plan
from acts import built, clip
from dsl import flag, flag_set, scene
from make_town import DISTRICTS as TOWN

DISTRICTS = [*TOWN, "castle"]
APART = 4  # ticks from one district's fall to the next: no tick carries two
# The hour the drowned town stands at, for good: the light is the dusk's last quarter hour, when the fog can still have a
# colour. By midnight the game's own clock turns every fog and sky black, whatever an atmosphere says.
NIGHT, DAY = 13300, 1000
SKIES = [
    {"id": "atmosphere/drowned", "precipitation": "none",
     "attributes": {"audio/background_music": {}, "visual/fog_color": "#8fd0cc", "visual/fog_start_distance": 16.0,
                    "visual/fog_end_distance": 120.0, "visual/sky_color": "#6fb4c0", "visual/sky_light_color": "#a8ffa8",
                    "visual/sky_light_factor": 0.7, "visual/water_fog_color": "#020405"},
     "tint": {"grass": "#8a9a78", "foliage": "#6f8068", "dry_foliage": "#8a7a58", "water": "#2c6468"}}]
SKIES += [
    {"id": "atmosphere/a-year-later", "precipitation": "none", "attributes": {
        "audio/background_music": {}, "visual/fog_color": "#dcecf4", "visual/fog_start_distance": 30.0, "visual/fog_end_distance": 95.0,
        "visual/sky_color": "#8cc4f0"}},
    {"id": "atmosphere/open-sea", "precipitation": "none", "attributes": {
        "audio/background_music": {}, "visual/fog_color": "#f4c8a4", "visual/fog_start_distance": 10.0, "visual/fog_end_distance": 64.0,
        "visual/sky_color": "#e8b8a8"}}]
# Around the square: from the castle's back wall to past the harbour's mouth, and short of the open sea's own sets.
EVERYWHERE = {"anchor": "anchor/node-square", "extent": [232, 128, 300]}


def run(function):
    return {"type": "run", "function": function}


def falls_down():
    """The pretty town is a ruin. It is the flag that does it, on the next tick (`part`), and every night beat stands
    behind the same flag."""
    return [scene("town/ruin", "The pretty town peels away and leaves a ruin."), flag(site_plan.RUINED)]


def tide_out():
    return [scene("town/tide-out", "The harbour lies empty, down to the mud."), run("tide_out"), flag("tide-is-out")]


def tide_in():
    """All of it at once, and the boat afloat. For water that creeps, run `tide_in_1` to `tide_in_8` over time and set
    `tide-is-in` after the last."""
    return [scene("town/tide-in", "The water rushes back, and the boat floats."),
            *(run("tide_in_%d" % n) for n in range(1, 9)), flag("tide-is-in")]


def sky(name, anchor, extent):
    return {"type": "set-atmosphere", "atmosphere": "atmosphere/" + name, "region": {"anchor": "anchor/" + anchor, "extent": extent}}


def later_year():
    """The quay and the smithy's yard a year later, by day, out in the open sea: fire it in the black before the shot, and
    `night_again()` after if the night goes on. The stations are `later-*`."""
    return [{"type": "set-time", "time": {"daytime": DAY + 2000}}, sky("a-year-later", "later-stand", [68, 48, 56]),
            {"type": "apply-edits", "batch": "batch/sets-later"}]


def dawn():
    """Two boats on the open sea as the sun comes up, one going, one coming. The stations are `dawn-boat`, `dawn-other`."""
    return [{"type": "set-time", "time": {"daytime": 23300}}, sky("open-sea", "dawn-boat", [36, 48, 30]),
            {"type": "apply-edits", "batch": "batch/sets-dawn"}]


def night_again():
    return [{"type": "set-time", "time": {"daytime": NIGHT}}]


def part():
    # A trigger's walls are proved against from the first step on, so the day's ways are proved with the ruin's rubble in
    # them too; dated to its own step, every block of the ruin would ask the flood proof a pass of its own.
    acts = {"the-town-falls": (site_plan.RUINED, [
                {"type": "set-time", "time": {"daytime": NIGHT}},
                {"type": "set-atmosphere", "atmosphere": "atmosphere/drowned", "region": EVERYWHERE},
                {"type": "sequence", "steps": [{"at_ticks": n * APART, "effects": [{"type": "apply-edits", "batch": "batch/ruin-" + b} for b in d]}
                                               for n, d in enumerate([("before-town", "before-castle"), *zip(DISTRICTS)])]},
                *(clip("bunting-" + n, "torn") for n in bunting.CORDS)]),
            "the-boat-grounds": ("tide-is-out", [run("boat_aground")]), "the-boat-lifts": ("tide-is-in", [run("boat_afloat")])}
    return {"assemblies": bunting.assemblies(), "conditions": [{"id": "condition/" + n, "subject": "party", "test": [flag_set(f)]} for n, (f, _) in acts.items()],
            # the cords go up in the moment the party is set down on the square, before anybody has looked
            "triggers": [{"id": "trigger/the-cords-hang", "at": "anchor/node-square", "on": {"on": "approach", "range": 12}, "once": True,
                          "effects": [built("bunting-" + n) for n in bunting.CORDS]},
                         *({"id": "trigger/" + n, "on": {"on": "when", "condition": "condition/" + n}, "once": True, "effects": e}
                           for n, (_, e) in acts.items())]}
