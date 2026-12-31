"""Every number of the fight, each in one place. Change one, run `python3 design/make.py`, build, and it is in the game.

Times are ticks: 20 ticks are one second. Lengths are blocks, speeds are blocks a tick (a player walks 0.216, sprints 0.28).
Angles are degrees. Damage and health are half hearts: a player has 20."""

# --- where he is, and when he sees you
BEAT_FROM_FIRE = 36        # how far from the fire the middle of his beat lies
BEAT_RADIUS = 13           # how wide a circle he rides while he has seen nobody
BEAT_SPEED = 0.11          # how fast he rides it
NOTICE_DISTANCE = 22       # he sees a player who comes this near; an arrow that hits him wakes him from any distance
NOTICE_TIME = 24           # from seeing you to doing anything about it
LEASH = 50                 # a player farther than this from the middle of his beat has left the fight
SAFE_BY_FIRE = 11          # a player this near the fire is not in the fight
FORGET_TIME = 100          # everybody has walked out of the fight for this long: he is whole again and back at his beat
FALLEN_TIME = 20           # everybody in the fight has fallen: he is whole again this soon

# --- his body
HEALTH = 160               # the whole of it; an iron sword's full blow takes 6
UNHORSED_AT = 80           # he is thrown when he has this much left
HORSE_SIZE = 1.3           # against an ordinary horse
RIDER_SIZE = 1.3           # against an ordinary armour stand, which is a player's height
WEAPON_LENGTH = 5.4        # butt to point
WEAPON_GRIP = 1.35         # how far from the butt his hand is when he rides
FOOT_GRIP = 2.0            # and when he stands: held shorter, it reaches less
BLADE_FROM = 0.7           # the part of the weapon that hurts begins this far beyond his hand
BLADE_THICK = 0.3          # how near the drawn weapon must pass to touch a player's body

# --- riding
RIDE_SPEED = 0.23          # closing on you
RIDE_TURN = 5              # degrees a tick he can turn while closing
ASIDE = 35                 # he keeps you this many degrees off his horse's nose, on his weapon side
NEAR = 3.5                 # he begins a near blow when you are this near
TOO_NEAR = 2.1             # he does not ride closer than this
BLOWS_BEFORE_RIDING_OFF = 3  # near blows he gives before he rides off to charge again
RIDE_OFF_TIME = 46         # how long he rides off
RIDE_OFF_SPEED = 0.4       # how fast
RIDE_OFF_TURN = 5          # degrees a tick
COME_ROUND_TIME = 28       # then he comes round to face you, and charges
COME_ROUND_TURN = 7        # degrees a tick
CHARGE_AFTER_FROM = 5      # nearer than this when he has come round, he does not charge but closes in
CHANCE_SWEEP = 42          # of a hundred near blows, how many are the quick sweep
CHANCE_CLEAVE = 36         # how many are the delayed cleave; the rest are the rearing horse

# --- the charge
CHARGE_FROM = 10           # he charges only from at least this far
CHARGE_AGAIN = 90          # at least this long between two charges
CHARGE_WIND = 28           # the lance comes down, before the run starts
CHARGE_LOCK = 7            # this long before the run he stops following you: the line is fixed
CHARGE_TURN = 7            # degrees a tick he can follow you with before that
CHARGE_SPEED = 0.85        # of the run
CHARGE_PAST = 8            # how far he runs on past where you stood
CHARGE_DAMAGE = 12         # lance or hooves, once
WHEEL_SPEED = 0.17         # the wide turn after it: how fast he walks
WHEEL_TURN = 3             # the wide turn after it: degrees a tick
WHEEL_TIME = 56            # the wide turn after it: how long he does nothing else

# --- the two near blows from the saddle: ONE wind-up, two endings
WIND = 16                  # the wind-up both share; 16 is 0.8 s, and nothing he does comes faster than this from rest
WIND_TURN = 4              # degrees a tick he follows you with while he winds up
WIND_LOCK = 4              # this long before a blow falls he stops following you
SWEEP_TIME = 5             # the quick sweep, right side round to the left
SWEEP_DAMAGE = 6
SWEEP_REST = 20            # what he needs after it: your opening
CLEAVE_HANG = 15           # how long the cleave hangs in the air after the shared wind-up
CLEAVE_TIME = 3            # its fall
CLEAVE_DAMAGE = 11
CLEAVE_REST = 32           # what he needs after it: your opening

# --- the horse rears and strikes the ground
REAR_TIME = 34             # from him gathering the reins (10) and the horse going up to the hooves coming down
RING_START = 1.5           # the ring's first radius
RING_REACH = 6.5           # its last radius; the circle on the ground shows it from the start
RING_SPEED = 0.5           # how fast it goes out
RING_JUMP = 0.35           # a player whose feet are higher than this is over it
RING_DAMAGE = 6            # a shield does not help
RING_REST = 26             # what he needs after it

# --- thrown from the horse
THROWN_TIME = 16           # in the air
THROWN_FAR = 3.5           # how far he is thrown
DOWN_TIME = 34             # on one knee: a free opening
RISE_TIME = 18             # getting up

# --- on foot
WALK_SPEED = 0.15          # closing on you
WALK_TURN = 9              # degrees a tick
RUN_FROM = 6               # farther than this he runs
RUN_SPEED = 0.25
FOOT_NEAR = 3.2            # he begins a blow when you are this near
FOOT_WIND = 15             # the opening all his standing blows share; 0.75 s
FOOT_TURN = 6              # degrees a tick he follows you with while he winds up
FOOT_LOCK = 3              # this long before a blow falls he stops following you
FOOT_SLASH_TIME = 4        # a quick slash
FOOT_SLASH_DAMAGE = 5
FOOT_BETWEEN = 12          # from the first slash to the second
FOOT_HANG = 16             # how long the heavy blow hangs before it falls
FOOT_HEAVY_TIME = 3
FOOT_HEAVY_DAMAGE = 10
FOOT_STEP = 0.14           # how fast he steps into a blow
FOOT_REST = 30             # what he needs after the whole chain
FOOT_SHORT_REST = 26       # what he needs after the single heavy blow
CHANCE_CHAIN = 55          # of a hundred, how often it is slash, slash, heavy; the rest is the heavy alone
LEAP_FROM = 5              # he may leap when you are at least this far
LEAP_TO = 12               # and at most this far
LEAP_AGAIN = 120           # at least this long between two leaps
LEAP_WIND = 18             # he crouches; the circle where he will land is shown
LEAP_LOCK = 4              # this long before he jumps the place is fixed
LEAP_TIME = 12             # in the air
LEAP_HIGH = 3.2            # how high
LEAP_REACH = 3.2           # the circle he strikes when he lands
LEAP_DAMAGE = 9
LEAP_REST = 32

# --- the player
SHIELD_ASKED = 3           # a shield counts when it is up at any moment from this long before a blow falls until it lands
SHIELD_COUNT = 400         # how many blows one player's shield can meet before the world is made anew (see `shields` in knight.py)
SHIELD_STOPS_HEAVY = 0.6   # the share of a charge, cleave or heavy blow a raised shield stops; it stops a sweep or slash whole, a ring or a leap not at all
KIT = [
    {"item": "minecraft:iron_sword", "count": 1},
    {"item": "minecraft:bow", "count": 1, "enchantments": {"minecraft:infinity": 1}},
    {"item": "minecraft:shield", "count": 1},
    {"item": "minecraft:potion", "count": 5, "flask": True, "contents": {"potion": "minecraft:strong_healing"}, "name": "Flask"},
    {"item": "minecraft:cooked_beef", "count": 16},
    {"item": "minecraft:arrow", "count": 1},
    {"item": "minecraft:iron_helmet", "count": 1},
    {"item": "minecraft:iron_chestplate", "count": 1},
    {"item": "minecraft:iron_leggings", "count": 1},
    {"item": "minecraft:iron_boots", "count": 1},
]

# --- the picture
SEEN_LATE = 2              # a moving body is drawn this many ticks behind where the server has it; blows are measured where it is drawn
