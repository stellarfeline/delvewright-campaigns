"""Every number of the weighty fighter, each in one place; the knight's are in `knight_numbers.py`. Change one, run `python3 design/make.py`, build, and it is in the game.

Times are ticks: 20 ticks are one second. Lengths are blocks; a player walks 4.3 and sprints 5.6 blocks a second.
Damage and health are half hearts: a player has 20."""

HEAVY = 0
WEIGHTS, STYLES = {"heavy": HEAVY}, ("thrown",)     # the feel that was chosen on the field: only it is here
CHOSEN = {"blow": 0, "weight": 0, "key": 3, "style": 0, "far": 0, "mode": 0}     # mode: 0 the weighty fighter, 1 the game's own sword
SWITCHED = True

# --- your light blows, a chain of two
#   wind  from the click to the blow falling      cut   how long the blade can touch       rest   what you need after it
#   next  this long before the rest is over the following blow may begin                   away   the same for a roll, and for the shield
BLOWS = {"A": {"first": {HEAVY: dict(wind=6, cut=2, rest=9, next=5, away=3)},
               "second": {HEAVY: dict(wind=5, cut=2, rest=10, next=4, away=4)}}}
BLOW_COST = {"first": 18, "second": 16}        # stamina
BLOW_DAMAGE = {"first": 7, "second": 8}
BLOW_TIPS = {"first": 13, "second": 14}        # how much of his balance it takes; he has 100
BLOW_REACH = 3.0           # how far the blade reaches from you
BLOW_WIDE = 100            # degrees, half to each side of where you look
BLOW_HIGH = 1.05           # how high over your feet the middle of the cut passes
BLOW_SLANT = 16            # degrees the cut leans: it begins high and ends low
BLOW_THICK = 0.35          # how near the blade must pass to touch a body
BLOW_STOP = 2              # ticks your blade stands still when it lands
REMEMBERED = 6             # a click or a roll pressed this long before you are free is kept, and happens when you are

# --- your heavy blow: sprint key + attack
BIG = dict(wind=14, cut=3, rest=16, next=6, away=7, cost=32, damage=16, tips=45,
           wide=70, reach=3.4, slant=40, high=1.0, stop=4,
           slow=0.45,              # the share of your speed you have while you raise it
           hard=(6, 16),           # from tick to tick his quick blows wound you and do not stop it; his heavy ones do
           lunge_at=10, lunge=(0.85, 0.06),   # with forward held: you are thrown after it so fast, along and up, at this tick
           late=2)                 # the sprint key may come this long after the click and it still counts

# --- your roll
#   throw  the speed it gives you, blocks a tick     hop    the speed upward      whole  ticks until you can act again
#   safe   the ticks in which nothing can touch you  next   this long before the end a blow may begin
ROLLS = {HEAVY: dict(throw=0.52, hop=0.16, whole=12, safe=(1, 6), next=3)}
STEP_BACK = {HEAVY: dict(throw=0.34, hop=0.10, whole=10, safe=(1, 3), next=3)}   # sneak tapped with no direction held
LEAP_HOP = 0.25            # the field's third style of roll, which is off here
ROLL_COST = 20
STEP_BACK_COST = 12
ROLL_DUCK = 1              # your body's size in the roll's middle; 1 is off
DOUBLE_TAP = 8             # the longest time from one press of a direction to the next that makes the two a double tap
SNEAK_FIRST = 8            # sneak held down first: the direction may follow this much later; after that it is a crouch and walks
SNEAK_TAPPED = 4           # sneak let go already: the direction may still follow this long after sneak went down
ASKED_ONCE = 4             # for so long after a roll is asked for, the rest of the same press asks for nothing
STEP_BACK_TAP = 5          # sneak alone, let go again this soon: a step back; held longer it is a crouch
KEY_CUE = False

# --- stamina
STAMINA = 100
STAMINA_BACK = 3           # a tick
STAMINA_WAIT = 16          # ticks without spending before it comes back
STAMINA_EMPTY = 40         # the same when a blow or a roll took the last of it: out of breath
GUARD_BACK = 1             # a tick, behind a raised shield

# --- poise: how much of his blows (see SHAKES in `knight_numbers.py`) you take before you stagger. It is the armour's
POISE = {"bare": 0, "iron": 15, "diamond": 27, "netherite": 39}
POISE_WAIT = 80            # so long after the last blow you are whole again
REEL_AT_MOST = 60          # a stagger is as long as the blow says; this only keeps one from never ending
FORGIVEN = 0

# --- the shield, in either hand's fight
SHIELD_RAISE = 0.3         # seconds from raising it to its stopping anything; the game's own is 0.25
SHIELD_STOPS_HEAVY = 0.6   # the share of a heavy blow it stops before it breaks; a light blow it stops whole, and the ring goes under it
SHIELD_BROKEN = 5          # seconds it is useless after it breaks; an axe makes it 5
SHIELD_TIRES = 80          # the game's own sword only: a second sweep or slash stopped within this long breaks it as well
SHIELD_SPEED = 0.5         # the share of your speed you have behind it; the game's own is 0.2

# --- the flask
SIPS = 5                   # full again when you rest or fall
SIP_HEALS = 8   # 4, 8 or 16: the game's own steps
SIP_TIME = 1.4             # seconds

# --- the player
PLAYER_SPEED = 0.1         # the game's own is 0.1
PLAYER_REACH = 3.0         # the game's own is 3
KIT = [{"item": "minecraft:iron_sword", "count": 1}]     # what the class hands over; the level puts the rest in your hands at once
WORN = "iron"              # the set a player begins in; the others stand at the camp: bare, iron, diamond, netherite
WOUND_TIPS = 160           # the game's own sword and bow: thousandths of his balance for each tenth of damage, so a full blow of 6 takes 9 or 10
