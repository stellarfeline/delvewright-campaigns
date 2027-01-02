"""Lays the fight over a finished build: python3 design/lay_over.py <build output>. It is the field's own laying-over, with this level's files and places."""
import os
import runpy

from place import FIGHTER

runpy.run_path(os.path.join(FIGHTER, "lay_over.py"), run_name="__main__")
