"""The stage documents: the mounted knight's own, with this level's name and words."""
import importlib.util
import os

from place import KNIGHT, NAME, ROOT

_at = importlib.util.spec_from_file_location("knight_documents", os.path.join(KNIGHT, "documents.py"))
_his = importlib.util.module_from_spec(_at)
_at.loader.exec_module(_his)
_his.NAME, _his.ROOT = NAME, ROOT
TITLE = "The Weighty Fighter"
_his.TEXT.update(
    title=TITLE, theme="One knight on one field, and a fighter whose every move has its price.",
    premise="A knight rides an empty field. Your sword is heavy, your breath is short, and every blow is a promise. There is a fire, and as many tries as you like.",
    blurb="A sword, a shield, a roll, and something for the pain.")
ARENA, CAMP, CAMPED, FIELD, NOOK = _his.ARENA, _his.CAMP, _his.CAMPED, _his.FIELD, _his.NOOK
PLACES = (("knight", (ARENA, CAMPED)),)
documents = _his.documents
