"""Lays the fight over a finished build: python3 design/lay_over.py <build output>

The engine refuses, in a look build too, most of what the fight is made of (see README.md), so the campaign gives it two small functions to read, and
everything in `beyond/` is put into the built datapack here, unread by any check. A build this has been run over is a look and never a release."""
import hashlib
import json
import os
import re
import sys

from documents import ARENA, CAMPED, NAME, ROOT


def main(out):
    data = os.path.join(out, "datapack", "data", NAME)
    with open(os.path.join(data, "function", "knight", "places.mcfunction")) as h:
        found = re.findall(r"positioned (-?\S+ -?\S+ -?\S+) run", h.read())
    places = dict(zip((ARENA, CAMPED), found))
    assert len(found) == 2, found
    laid = {}
    for top, _, names in os.walk(os.path.join(ROOT, "beyond")):
        for name in sorted(names):
            path = os.path.join(top, name)
            with open(path) as h:
                text = h.read()
            text = re.sub(r"\{\{pos:([^}]+)\}\}", lambda m: places[m[1]], text)
            text = re.sub(r"\{\{own:([^}]+)\}\}", lambda m: NAME + ":" + m[1], text)
            assert "{{" not in text, path
            to = os.path.join(data, os.path.relpath(path, os.path.join(ROOT, "beyond")))
            os.makedirs(os.path.dirname(to), exist_ok=True)
            with open(to, "w") as h:
                h.write(text)
            laid[os.path.relpath(to, out)] = hashlib.sha256(text.encode()).hexdigest()
    print("laid over: %d files the engine has not read" % len(laid))
    with open(os.path.join(out, "laid-over.json"), "w") as h:
        json.dump({"look_only": True, "unread_by_the_engine": laid}, h, indent=1, sort_keys=True)
    # an image is kept under its manifest's hash, so the manifest says which fight this is
    with open(os.path.join(out, "laid-over.json"), "rb") as h:
        which = hashlib.sha256(h.read()).hexdigest()
    path = os.path.join(out, "manifest.json")
    with open(path) as h:
        text = h.read()
    mark = '"look_only": true'
    assert text.count(mark) == 1, "the fight is laid over a look build only"
    with open(path, "w") as h:
        h.write(text.replace(mark, '"laid_over": "%s",\n  %s' % (which, mark)))


main(sys.argv[1])
