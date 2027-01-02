"""Every number of the knight, each in one place; yours are in `combat_numbers.py`. Change one, run `python3 design/make.py`, build, and it is in the game.

Times are ticks: 20 ticks are one second. Lengths are blocks, speeds are blocks a tick (a player walks 0.216, sprints 0.28).
Angles are degrees. Damage and health are half hearts: a player has 20."""

# --- where he is, and when he sees you
BEAT_FROM_FIRE = 50        # how far from the fire the middle of his beat lies
BEAT_RADIUS = 13           # how wide a circle he rides while he has seen nobody
BEAT_SPEED = 0.11          # how fast he rides it
NOTICE_DISTANCE = 22       # he sees a player who comes this near; an arrow that hits him wakes him from any distance
NOTICE_TIME = 24           # from seeing you to doing anything about it
LEASH = 64                 # a player farther than this from HIM, wherever he has ridden to, is out of his reach
SAFE_BY_FIRE = 11          # a player this near the fire is not in the fight
FORGET_TIME = 100          # everybody has gone back to the fire's safety for this long: he is whole again and back at his beat
LONG_GONE = 500            # everybody has been out of his reach for this long: the same
FALLEN_TIME = 20           # everybody in the fight has fallen: he is whole again this soon

# --- his body
HEALTH = 250               # the whole of it; an iron sword's full blow takes 6
UNHORSED_AT = 125          # he is thrown when he has this much left
HORSE_SIZE = 1.3           # against an ordinary horse
RIDER_SIZE = 1.3           # against an ordinary armour stand, which is a player's height
WEAPON_LENGTH = 5.4        # butt to point
WEAPON_GRIP = 1.35         # how far from the butt his hand is when he rides
FOOT_GRIP = 2.0            # and when he stands: held shorter, it reaches less
BLADE_FROM = 0.7           # the part of the weapon that hurts begins this far beyond his hand
BLADE_THICK = 0.3          # how near the drawn weapon must pass to touch a player's body

# --- his balance: your blows fill a gauge (the yellow bar); full, he is open. How much each of yours fills is in `combat_numbers.py`
BALANCE = 100              # the whole of it
BALANCE_WAIT = 50          # so long after the last blow on him it begins to empty
BALANCE_BACK = 1           # a tick
OPEN_TIME = 54             # how long he is open: hanging in the saddle, or on one knee
OPEN_RISE = 12             # and then needs to be himself again
OPEN_AGAIN = 130           # from the end of that time, nothing fills the gauge for so long
OPEN_HURTS = 1.3           # times what a blow does to him while he is open
BALANCE_SHOWN = True       # the yellow bar under his health

# --- riding
RIDE_SPEED = 0.27          # closing on you
RIDE_TURN = 10             # degrees a tick he can turn while closing
ASIDE = 35                 # he keeps you this many degrees off his horse's nose, on his weapon side
NEAR = 4.3                 # he begins a near blow when you are this near
TOO_NEAR = 2.1             # he does not ride closer than this
BLOWS_BEFORE_RIDING_OFF = 4  # near attacks (a chain is one) he gives before he rides off to charge again
RIDE_OFF_TIME = 46         # how long he rides off
RIDE_OFF_SPEED = 0.4       # how fast
RIDE_OFF_TURN = 5          # degrees a tick
COME_ROUND_TIME = 28       # then he comes round to face you, and charges
COME_ROUND_TURN = 9        # degrees a tick
CHARGE_AFTER_FROM = 12     # nearer than this when he has come round, he does not charge but closes in
DRINK_SEEN = 6             # a swallow is remembered this long
CHARGE_AT_DRINK = 8        # he sees you drink: from this far he charges at once, nearer he closes in
WHEEL_LEAST = 16           # even for that he first rides out this much of the turn after a charge

# --- the charge
CHARGE_FROM = 13           # he charges only from at least this far
CHARGE_AGAIN = 90          # at least this long between two charges
CHARGE_WIND = 28           # the lance comes down, before the run starts
CHARGE_LOCK = 9            # this long before the run he stops following you
CHARGE_TURN = 7            # degrees a tick he can follow you with before that
CHARGE_STEER = 0.6         # in the run he still bends toward you by this many degrees a tick
CHARGE_FIXED = 16          # until he is this near; from there the line is straight
CHARGE_SPEED = 0.85        # of the run
CHARGE_PAST = 8            # how far he runs on past where you stood
CHARGE_DAMAGE = 20         # his own lance or his horse, once a charge
GHOSTS = 2                 # phantoms on each side of him
GHOST_APART = 3.0          # from him to the first, and from each to the next
GHOST_BEHIND = 2.2         # each rides this much farther back than the one inside it
GHOST_AT = 5               # into the wind-up: they part from him
GHOST_PART_TIME = 9        # and take this long to reach their places
GHOST_DAMAGE = 9           # once a charge, however many of them touch you
WHEEL_SPEED = 0.17         # the wide turn after it: how fast he walks
WHEEL_TURN = 3             # the wide turn after it: degrees a tick
WHEEL_TIME = 44            # the wide turn after it: how long he does nothing else

# --- what he does near you from the saddle. He looks only at where you stand: how near, and on which side of his horse.
# Each row is a list of weights: of so many in all, how often each.
HUG = 3.1                  # nearer than this (from the middle of the horse) you are too close for the long blows, and he answers at once, on any side
SIDE_FROM, BEHIND_FROM = 55, 130   # degrees off the horse's nose where its side begins, and where its back
MIX_FRONT = {"cut": 62, "rear": 14, "cleave": 12, "sweep": 12}   # touching him, before the horse
MIX_RIGHT = {"cut": 38, "butt": 27, "shoulder": 27, "cleave": 8}  # on his weapon side
MIX_LEFT = {"cut": 48, "shoulder": 44, "sweep": 8}                # on the other side
MIX_BEHIND = {"kick": 62, "cut": 14, "butt": 24}                  # behind him
MIX_REACH = {"cut": 50, "sweep": 20, "cleave": 16, "rear": 14}    # before him, farther than HUG and no farther than NEAR

# --- light blows: quick, weak, in chains. The saddle first
CUT_WIND = 7               # the wind-up of every cut; 20 is a second. The lance is snatched short and low, where a heavy blow raises it high
CUT_TIME = 3               # the cut itself, right round to left; the next one comes back from left to right
CUT_DAMAGE = 8
CUT_GRIP = 1.9             # the lance is held this far from its butt for a cut
CUT_TURN = 9               # degrees a tick the horse turns with you during any light blow's wind-up
CUT_LOCK = 1               # this long before a light blow falls he stops following you
CUT_LOW = 2.6              # nearer than this he cuts steeply down beside the horse, farther he cuts flat and long
BUTT_WIND = 7              # the lance's other end, swung down and back along his right side
BUTT_TIME = 3
BUTT_DAMAGE = 7
SHOULDER_WIND = 8          # the horse steps away from you first: that is the sign
SHOULDER_TIME = 4          # then it is thrown sideways into you
SHOULDER_AWAY = 0.07       # blocks a tick it steps away
SHOULDER_SPEED = 0.36      # blocks a tick it comes back
SHOULDER_DAMAGE = 8
CHAIN = {1: 24, 2: 44, 3: 32}   # of a hundred light attacks, how many are one blow, two, three
CHAIN_ENDS_HEAVY = 22      # of a hundred chains of two or three, how many have a heavy blow for their last
CHAIN_HOLDS = 22           # of a hundred light blows, how many are held back a moment before they fall
CHAIN_HOLD = 6             # that moment
CHAIN_NEAR = 4.6           # the next of a chain comes only if you are still this near
MIX_LINK = {"cut": 66, "other": 34}   # within a chain: a cut, or what answers the side you stand on (butt, shoulder, kick)
LIGHT_REST = 11            # what he needs after one light blow
CHAIN_REST = 23            # what he needs after a chain: your opening

# --- the two long blows from the saddle: ONE wind-up, two endings
WIND = 16                  # the wind-up both share; 16 is 0.8 s
WIND_TURN = 8              # degrees a tick he follows you with while he winds up
WIND_LOCK = 3              # this long before a blow falls he stops following you
SWEEP_TIME = 5             # the quick sweep, right side round to the left
SWEEP_DAMAGE = 10
SWEEP_REST = 17            # what he needs after it: your opening
BACK_NEAR = 4.2            # whoever is still this near when the sweep has passed gets it a second time, from the left
BACK_WIND = 11             # which he shows this long
BACK_REST = 20
CLEAVE_HANG = 15           # how long the cleave hangs in the air after the shared wind-up
CLEAVE_TIME = 3            # its fall
CLEAVE_DAMAGE = 18
CLEAVE_REST = 28           # what he needs after it: your opening

# --- the horse rears and strikes the ground
REAR_TIME = 34             # from him gathering the reins (10) and the horse going up to the hooves coming down
RING_START = 1.5           # the ring's first radius
RING_REACH = 6.5           # its last radius; the circle on the ground shows it from the start
RING_SPEED = 0.5           # how fast it goes out
RING_JUMP = 0.35           # a player whose feet are higher than this is over it
HOOVES_REACH = 3.0         # whoever still stands under the hooves, this far before him, is struck by them and not by the ring
HOOVES_DAMAGE = 17
RING_DAMAGE = 12           # a shield does not help
RING_REST = 24             # what he needs after it

# --- the horse kicks at what is behind it
KICK_WIND = 9              # the horse drops its head and stamps
KICK_FROM, KICK_TO = 1.5, 3.9  # where behind him the hooves strike
KICK_HALF = 1.15           # and how far to either side
KICK_TIME = 3
KICK_DAMAGE = 9
KICK_REST = 14

# --- thrown from the horse
THROWN_TIME = 16           # in the air
THROWN_FAR = 3.5           # how far he is thrown
DOWN_TIME = 28             # on one knee: a free opening
RISE_TIME = 18             # getting up

# --- on foot
WALK_SPEED = 0.17          # closing on you
WALK_TURN = 14             # degrees a tick
RUN_FROM = 3.4             # farther than this he runs; less than FOOT_NEAR, or whoever walks backward is never reached
RUN_SPEED = 0.27
FOOT_NEAR = 4.0            # he begins a blow when you are this near
FOOT_HUG = 2.0             # nearer than this he answers at once, on any side
FOOT_MIX_FRONT = {"cut": 50, "bash": 30, "chain": 10, "heavy": 10}   # touching him, before him
FOOT_MIX_SIDE = {"cut": 46, "whirl": 54}                             # touching him, beside or behind him
FOOT_MIX_REACH = {"cut": 52, "whirl": 12, "chain": 20, "heavy": 16}  # farther than FOOT_HUG
FOOT_MIX_LINK = {"cut": 66, "other": 34}   # within a chain: a cut, or a shoulder before him and the whirl beside and behind him
FOOT_CUT_WIND = 7          # his quick cuts: wind-up, right to left and back again
FOOT_CUT_TIME = 3
FOOT_CUT_DAMAGE = 7
FOOT_CUT_GRIP = 2.5        # held shorter than for the long blows
FOOT_CUT_TURN = 13         # degrees a tick he turns with you in a light blow's wind-up
FOOT_CUT_STEP = 0.16       # how fast he steps into it
WHIRL_WIND = 8             # he crouches with the blade drawn back,
WHIRL_TIME = 5             # and spins once round: it reaches every side of him
WHIRL_DAMAGE = 8
BASH_WIND = 7              # he draws his shoulder back,
BASH_TIME = 4              # and throws it at you
BASH_SPEED = 0.36          # blocks a tick
BASH_DAMAGE = 7
FOOT_LIGHT_REST = 10       # what he needs after one light blow
FOOT_CHAIN_REST = 22       # what he needs after a chain of them: your opening
FOOT_WIND = 15             # the opening his long standing blows share; 0.75 s
FOOT_TURN = 9              # degrees a tick he follows you with while he winds up
FOOT_LOCK = 3              # this long before a blow falls he stops following you
FOOT_SLASH_TIME = 4        # a quick slash
FOOT_SLASH_DAMAGE = 8
FOOT_BETWEEN = 12          # from the first slash to the second
FOOT_HANG = 16             # how long the heavy blow hangs before it falls
FOOT_HEAVY_TIME = 3
FOOT_HEAVY_DAMAGE = 15
FOOT_STEP = 0.14           # how fast he steps into a blow
FOOT_REST = 26             # what he needs after the whole chain
FOOT_SHORT_REST = 22       # what he needs after the single heavy blow
LEAP_FROM = 5              # he may leap when you are at least this far
LEAP_TO = 12               # and at most this far
LEAP_AGAIN = 120           # at least this long between two leaps
LEAP_WIND = 18             # he crouches; the circle where he will land is shown
LEAP_LOCK = 4              # this long before he jumps the place is fixed
LEAP_TIME = 12             # in the air
LEAP_HIGH = 3.2            # how high
LEAP_REACH = 3.2           # the circle he strikes when he lands
LEAP_DAMAGE = 16
LEAP_REST = 26

# --- how a blow throws you: (along, up) in blocks a tick on top of the small push the game gives every blow, and which way, in degrees to
# the right of the way he faces; "out" is away from the middle of the ring. Armour that resists being pushed takes its share off.
PUSH = {
    "charge": (1.05, 0.12, 0),
    "ghost": (0.3, 0.0, 0),
    "sweep": (0.65, 0.0, -100),
    "backsweep": (0.65, 0.0, 100),
    "cleave": (0.05, -0.3, 0),
    "hooves": (0.25, -0.2, 0),
    "ring": (0.75, 0.5, "out"),
    "kick": (0.45, 0.05, 180),
    "cut": (0.12, 0.0, -60),
    "backcut": (0.12, 0.0, 60),
    "butt": (0.15, 0.0, 120),
    "shoulder_r": (0.4, 0.0, 90),
    "shoulder_l": (0.4, 0.0, -90),
    "foot_cut": (0.08, 0.0, -45),
    "foot_backcut": (0.08, 0.0, 45),
    "whirl": (0.12, 0.0, "out"),
    "bash": (0.4, 0.0, 0),
    "slash": (0.15, 0.0, -45),
    "backslash": (0.15, 0.0, 45),
    "heavy": (0.08, -0.25, 0),
    "leap": (0.5, 0.1, "out"),
}
PUSH_HELD = 0.4            # the share of it that reaches you through a shield

# --- being hit
STAGGER = {"ghost": 9, "sweep": 11, "backsweep": 11, "slash": 8, "backslash": 8, "hooves": 17, "ring": 13, "kick": 9, "cleave": 18, "heavy": 17, "leap": 17, "charge": 18,
           "cut": 5, "backcut": 5, "butt": 5, "shoulder_r": 7, "shoulder_l": 7, "foot_cut": 5, "foot_backcut": 5, "whirl": 6, "bash": 7}  # how long you are beside yourself
STAGGER_HELD = 10          # the same when a heavy blow breaks through your shield
STAGGER_OPENED = 20        # the same when it was your stamina that gave out behind it
STAGGER_FREE = 18          # after it, nothing can stagger you again for this long
STAGGER_SPEED = 0.35       # the share of your speed you have meanwhile
STAGGER_SWING = 0.1        # the share of the speed your sword comes ready with meanwhile; its blows do nothing
STAGGER_NOD = {"light": 3, "heavy": 7}  # your head drops this many degrees; heavy is a stagger of 13 and more

# --- how hard each blow comes: against your poise (when that is used up you stagger), and against your stamina when your shield stops it
SHAKES = {"charge": 99, "ghost": 20, "sweep": 24, "backsweep": 24, "cleave": 99, "hooves": 99, "ring": 99, "kick": 16, "cut": 12, "backcut": 12, "butt": 12, "shoulder_r": 16, "shoulder_l": 16,
          "foot_cut": 12, "foot_backcut": 12, "whirl": 14, "bash": 18, "slash": 22, "backslash": 22, "heavy": 99, "leap": 99}
GUARD_COST = {"ghost": 25, "sweep": 34, "backsweep": 34, "kick": 22, "cut": 16, "backcut": 16, "butt": 16, "shoulder_r": 22, "shoulder_l": 22,
              "foot_cut": 16, "foot_backcut": 16, "whirl": 18, "bash": 24, "slash": 30, "backslash": 30}   # what is not here breaks the shield, or goes under it

# --- the picture
SEEN_LATE = 2              # a moving body is drawn this many ticks behind where the server has it; blows are measured where it is drawn

# what his blows ask of the player's side
from combat_numbers import KIT, PLAYER_REACH, PLAYER_SPEED, SHIELD_BROKEN, SHIELD_RAISE, SHIELD_STOPS_HEAVY, SHIELD_TIRES, WORN, WOUND_TIPS  # noqa: E402,F401
