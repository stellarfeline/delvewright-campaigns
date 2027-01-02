"""Which campaign this is, and where the parts it shares with the two levels beside it lie. Import this first."""
import os
import sys

NAME = "combat-step2"
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KNIGHT, FIGHTER = (os.path.join(os.path.dirname(ROOT), *where) for where in (("mounted-knight-demo", "design"), ("combat-step1", "design")))
for shared in (KNIGHT, FIGHTER):     # behind this folder: a file of the same name here comes first
    if shared not in sys.path:
        sys.path.append(shared)
