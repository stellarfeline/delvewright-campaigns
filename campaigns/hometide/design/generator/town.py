"""The town in its two states, as effects the story calls. What each state is built of is worked out by `make_town.py`
(`dress.py` the day's own work, `ruin.py` the drowned town, `tide.py` the harbour) and laid by `site_plan.py`."""
import bunting
import site_plan
import table
from acts import built, clip
from dsl import flag, flag_set, say
from make_town import DISTRICTS as TOWN
from marks import MARKS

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
    return [flag(site_plan.RUINED)]


def tide_out():
    return [run("tide_out"), run("boat_aground"), say("The harbour is empty. The boat lies on the mud, chained up, with no sail.")]


def sky(name, anchor, extent):
    return {"type": "set-atmosphere", "atmosphere": "atmosphere/" + name, "region": {"anchor": "anchor/" + anchor, "extent": extent}}


# The whole town's sky is two thousand commands. It is laid in strips from west to east, a tick apart, the square's first: a mark,
# and how far the strip reaches north and south of it. No other strip reaches the table: the party still sits at it when they are laid.
STRIPS = [("fire-square", 27), ("roll-high-6", 22), ("walk-2", 20), ("mid", 25), ("walk-4", 16), ("doors", 25), ("guest-stand", 49),
          ("node-road-6", 17), ("fire-road", 51), ("bridge", 60)]


def strip(name, k):
    anchor, reach = STRIPS[k]
    x = next((m[anchor][0][0] for m in MARKS.values() if anchor in m), 95)  # the town's own mark, on the road north, is at x 95
    middle, half = MARKS["square"]["table"][0][0] + 1, EVERYWHERE["extent"][0]
    return sky(name, anchor, [half + abs(x - middle), 128, reach])


def far_sky(name, at=0):
    """Rows of a sequence: every strip but the square's."""
    return [(at + k, [strip(name, k)]) for k in range(1, len(STRIPS))]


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
                strip("drowned", 0),  # the rest of it is laid before, while the party has its eyes shut (`turn.awake`)
                {"type": "sequence", "steps": [{"at_ticks": n * APART, "effects": [{"type": "apply-edits", "batch": "batch/ruin-" + b} for b in d]}
                                               for n, d in enumerate([("before-town", "before-castle"), *zip(DISTRICTS)])]},
                *(clip("bunting-" + n, "torn") for n in bunting.CORDS)])}
    return {"assemblies": bunting.assemblies(), "conditions": [{"id": "condition/" + n, "subject": "party", "test": [flag_set(f)]} for n, (f, _) in acts.items()],
            # the cords go up in the moment the party is set down on the square, before anybody has looked
            "triggers": [{"id": "trigger/the-cords-hang", "at": "anchor/node-square", "on": {"on": "approach", "range": 12}, "once": True,
                          "effects": [*(built("bunting-" + n) for n in bunting.CORDS), table.COVERED]},
                         *({"id": "trigger/" + n, "on": {"on": "when", "condition": "condition/" + n}, "once": True, "effects": e}
                           for n, (_, e) in acts.items())]}
