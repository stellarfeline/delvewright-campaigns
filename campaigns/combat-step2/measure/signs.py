"""What the bot must know of the knight, from his own numbers: python3 measure/signs.py > signs.json. For each state: the ticks at which it can hurt, and its last tick."""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "design"))
import place  # noqa: E402,F401
import knight  # noqa: E402
import knight_numbers as N  # noqa: E402

lig = lambda w, t, end: {"hits": [w + 1], "over": w + t, "end": w + t + end, "light": True}
A = N.FOOT_WIND
B = A + N.FOOT_SLASH_TIME
C = B + N.FOOT_BETWEEN
D = C + N.FOOT_SLASH_TIME
H = D + N.FOOT_HANG
S = {
    "cut": lig(N.CUT_WIND, N.CUT_TIME, N.LIGHT_REST), "backcut": lig(N.CUT_WIND, N.CUT_TIME, N.LIGHT_REST), "butt": lig(N.BUTT_WIND, N.BUTT_TIME, N.LIGHT_REST), "shoulder": lig(N.SHOULDER_WIND, N.SHOULDER_TIME, N.LIGHT_REST),
    "kick": lig(N.KICK_WIND, N.KICK_TIME, N.KICK_REST), "foot_cut": lig(N.FOOT_CUT_WIND, N.FOOT_CUT_TIME, N.FOOT_LIGHT_REST), "foot_backcut": lig(N.FOOT_CUT_WIND, N.FOOT_CUT_TIME, N.FOOT_LIGHT_REST),
    "whirl": lig(N.WHIRL_WIND, N.WHIRL_TIME + 1, N.FOOT_LIGHT_REST - 1), "bash": lig(N.BASH_WIND, N.BASH_TIME, N.FOOT_LIGHT_REST),
    "sweep": {"hits": [N.WIND + 2], "over": N.WIND + N.SWEEP_TIME, "end": N.WIND + N.SWEEP_TIME + N.SWEEP_REST}, "back": {"hits": [N.BACK_WIND + 1], "over": N.BACK_WIND + N.SWEEP_TIME, "end": N.BACK_WIND + N.SWEEP_TIME + N.BACK_REST},
    "cleave": {"hits": [N.WIND + N.CLEAVE_HANG + 1], "over": N.WIND + N.CLEAVE_HANG + N.CLEAVE_TIME, "end": N.WIND + N.CLEAVE_HANG + N.CLEAVE_TIME + N.CLEAVE_REST, "heavy": True},
    "rear": {"hits": [N.REAR_TIME], "over": N.REAR_TIME + 11, "end": N.REAR_TIME + N.RING_REST, "heavy": True},
    "chain": {"hits": [A + 1, C + 1, H + 1], "over": H + N.FOOT_HEAVY_TIME, "end": H + N.FOOT_HEAVY_TIME + N.FOOT_REST}, "heavy": {"hits": [A + N.FOOT_HANG + 1], "over": A + N.FOOT_HANG + N.FOOT_HEAVY_TIME, "end": A + N.FOOT_HANG + N.FOOT_HEAVY_TIME + N.FOOT_SHORT_REST, "heavy": True},
    "leap": {"hits": [N.LEAP_WIND + N.LEAP_TIME + N.SEEN_LATE], "over": N.LEAP_WIND + N.LEAP_TIME + N.SEEN_LATE, "end": N.LEAP_WIND + N.LEAP_TIME + N.SEEN_LATE + N.LEAP_REST, "heavy": True},
    "charge_wind": {"hits": [], "over": N.CHARGE_WIND, "end": N.CHARGE_WIND}, "charge_run": {"hits": [], "over": 999, "end": 999},
    "reel": {"hits": [], "over": 0, "end": N.OPEN_TIME + N.OPEN_RISE}, "foot_reel": {"hits": [], "over": 0, "end": N.OPEN_TIME + N.OPEN_RISE}, "thrown": {"hits": [], "over": N.THROWN_TIME, "end": N.THROWN_TIME + N.DOWN_TIME + N.RISE_TIME},
}
print(json.dumps({"states": knight.STATES, "signs": S, "shared": {"sweep": N.WIND, "cleave": N.WIND, "chain": A, "heavy": A}, "charge_speed": N.CHARGE_SPEED}))
