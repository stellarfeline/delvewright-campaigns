"""Every number of the trial, each in one place. Change one, run `python3 design/make.py`, build, lay over, and it is in the game.

Times are ticks: 20 ticks are one second. Lengths are blocks; a player walks 4.3 and sprints 5.6 blocks a second.
Damage and health are half hearts: a player has 20. HEAVY and LIGHT are the two settings of the weight block at the camp."""

HEAVY, LIGHT = 0, 1
CHOSEN = {"blow": 0, "weight": 0, "key": 3, "style": 0, "far": 0}     # which block of each row is on for a player who has pressed none, counted from 0

# --- your blow. For each way of striking (A, B, C) and each weight:
#   wind  from the click to the blow falling      cut   how long the blade can touch       rest   what you need after it
#   next  this long before the rest is over the following blow may begin                   away   the same for a roll
BLOWS = {
    "A": {"first": {HEAVY: dict(wind=6, cut=2, rest=9, next=5, away=3), LIGHT: dict(wind=4, cut=2, rest=7, next=4, away=4)},     # you raise it, then it falls
          "second": {HEAVY: dict(wind=5, cut=2, rest=10, next=4, away=4), LIGHT: dict(wind=4, cut=2, rest=8, next=3, away=4)}},
    "B": {"first": {HEAVY: dict(wind=0, cut=1, rest=15, next=5, away=3), LIGHT: dict(wind=0, cut=1, rest=11, next=4, away=4)},    # it falls on the click
          "second": {HEAVY: dict(wind=0, cut=1, rest=15, next=4, away=4), LIGHT: dict(wind=0, cut=1, rest=11, next=3, away=4)}},
    "C": {"first": {HEAVY: dict(wind=3, cut=2, rest=12, next=5, away=3), LIGHT: dict(wind=2, cut=2, rest=9, next=4, away=4)},     # a short draw, then it falls
          "second": {HEAVY: dict(wind=3, cut=2, rest=12, next=4, away=4), LIGHT: dict(wind=2, cut=2, rest=9, next=3, away=4)}},
}
BLOW_COST = {"first": 18, "second": 16}        # stamina
BLOW_DAMAGE = {"first": 6, "second": 7}
BLOW_REACH = 3.0           # how far the blade reaches from you
BLOW_WIDE = 100            # degrees, half to each side of where you look
BLOW_HIGH = 1.05           # how high over your feet the middle of the cut passes
BLOW_SLANT = 16            # degrees the cut leans: it begins high and ends low
BLOW_THICK = 0.35          # how near the blade must pass to touch a body
BLOW_STOP = 2              # ticks your blade and the one you struck stand still when it lands
REMEMBERED = 6             # a click or a roll pressed this long before you are free is kept, and happens when you are

# --- your roll, by weight
#   throw  the speed it gives you, blocks a tick     hop    the speed upward      whole  ticks until you can act again
#   safe   the ticks in which nothing can touch you  next   this long before the end a blow may begin
ROLLS = {HEAVY: dict(throw=0.52, hop=0.16, whole=12, safe=(1, 6), next=3),
         LIGHT: dict(throw=0.70, hop=0.18, whole=10, safe=(1, 7), next=3)}
STEP_BACK = {HEAVY: dict(throw=0.34, hop=0.10, whole=10, safe=(1, 3), next=3),   # the roll with no direction held
             LIGHT: dict(throw=0.44, hop=0.10, whole=8, safe=(1, 4), next=3)}
BURSTS = {HEAVY: dict(speed=2.6, lasts=5), LIGHT: dict(speed=3.2, lasts=5)}       # the other style: times your own walking speed, for so long
LEAP_HOP = 0.25            # the third style, with the jump key only: your own game lifts you this fast the moment the key goes down, and the throw follows when the server answers
LEAPS = {"roll": {HEAVY: (0.37, -0.20), LIGHT: (0.53, -0.20)}, "step_back": {HEAVY: (0.17, -0.20), LIGHT: (0.21, -0.20)}}   # its throw, along and up; less than the first style's, since in the air nothing slows you
ROLL_COST = 20
STEP_BACK_COST = 12
ROLL_DUCK = 1              # your body's size in the roll's middle; the view goes down with it. 1 is off: a smaller body near a wall is pulled back when it grows again
DOUBLE_TAP = 8             # the longest time from one press of a direction to the next that makes the two a double tap; the game's own, for its sprint, is 7
SNEAK_FIRST = 8            # sneak held down first: the direction may follow this much later; after that it is a crouch and walks
SNEAK_TAPPED = 4           # sneak let go already: the direction may still follow this long after sneak went down
ASKED_ONCE = 4             # for so long after a roll is asked for, the rest of the same press asks for nothing

# --- stamina
STAMINA = 100
STAMINA_BACK = 3           # a tick
STAMINA_WAIT = 16          # ticks without spending before it comes back

# --- the post and its beam
POST_SEES = 11             # it swings while somebody is this near
POST_PAUSE = 26            # between two swings
POST_TURN = 9              # degrees a tick it follows you with while it draws back
POST_LOCK = 4              # this long before the beam moves it stops following you
BEAM_LONG = 4.6            # from the post to its end
BEAM_THICK = 0.5
BEAM_HIGH = 0.62           # the middle of the beam over the ground; a plain jump clears it
SWEEP_WIND = 16            # it draws back to one side
SWEEP_TIME = 7             # and goes round to the other
SWEEP_WIDE = 115           # degrees to each side
SWEEP_DAMAGE = 7
OVERHEAD_WIND = 16         # it goes up and back
OVERHEAD_TIME = 4          # and comes down
OVERHEAD_DAMAGE = 10
LATE = 14                  # the late versions hang this much longer before they move
BEAM_REST = 18             # before it is upright again
BEAM_SEEN_LATE = 1         # a moving thing is drawn this many ticks behind where the server has it; blows are measured where it is drawn
PUSH = {"sweep": (0.75, 0.22), "overhead": (0.35, 0.05)}   # how it throws you: along, up
STAGGER = {"sweep": 15, "overhead": 20}   # how long you can do nothing
STAGGER_SPEED = 0.35       # the share of your speed you have meanwhile
STAGGER_NOD = 5            # degrees your head drops
STEADY = 18                # after it, nothing staggers you for this long
FORGIVEN = 4               # with "forgiven" on, a blow that reaches you waits this long for a roll already on its way

# --- the dummy
DUMMY_LEAN = 26            # degrees it goes over when struck
NUMBER_SHOWN = 22          # how long the damage number stands

# --- the flask
SIPS = 5
SIP_HEALS = 8
SIP_TIME = 1.4             # seconds
SIPS_BACK = 300            # ticks after the last sip it is full again; at the camp at once

# --- what answers on your own machine, with no delay at all
KEY_CUE = True             # the sword draws in the moment the roll's key goes down (jump key only), before the server knows
