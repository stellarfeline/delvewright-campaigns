"""Lays the trial over a finished build: python3 design/lay_over.py <build output>

The engine refuses, in a look build too, most of what this is made of (see README.md), so the campaign gives it two small functions to read, and everything in
`beyond/` is put into the built datapack here and everything in `pack/` into the built resource pack, unread by any check. A build this has been run over is a
look and never a release."""
import hashlib
import io
import json
import os
import re
import sys
import zipfile

from documents import CAMPED
from out import NAME, ROOT


def walk(top):
    for folder, _, names in sorted(os.walk(top)):
        for name in sorted(names):
            path = os.path.join(folder, name)
            yield path, os.path.relpath(path, top)


def main(out):
    data = os.path.join(out, "datapack", "data")
    with open(os.path.join(data, NAME, "function", "fight", "places.mcfunction")) as h:
        found = re.findall(r"positioned (-?\S+ -?\S+ -?\S+) run", h.read())
    assert len(found) == 1, found
    laid = {}
    for path, name in walk(os.path.join(ROOT, "beyond")):
        with open(path) as h:
            text = h.read().replace("{{pos:%s}}" % CAMPED, found[0])
        assert "{{" not in text, path
        to = os.path.join(data, name[2:] if name.startswith("@" + os.sep) else os.path.join(NAME, name))   # `@` holds what goes into the game's own namespace
        os.makedirs(os.path.dirname(to), exist_ok=True)
        with open(to, "w") as h:
            h.write(text)
        laid[os.path.relpath(to, out)] = hashlib.sha256(text.encode()).hexdigest()

    zipped, held = os.path.join(out, "resourcepack.zip"), {"pack.mcmeta": b'{"pack":{"description":"One Blow, One Roll","min_format":75,"max_format":75}}\n'}
    if os.path.exists(zipped):
        with zipfile.ZipFile(zipped) as z:
            held = {n: z.read(n) for n in z.namelist()}
    for path, name in walk(os.path.join(ROOT, "pack")):
        with open(path, "rb") as h:
            held[name.replace(os.sep, "/")] = h.read()
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_STORED) as z:
        for name in sorted(held):
            z.writestr(zipfile.ZipInfo(name, (1980, 1, 1, 0, 0, 0)), held[name])
    with open(zipped, "wb") as h:
        h.write(buffer.getvalue())
    laid["resourcepack.zip"] = hashlib.sha256(buffer.getvalue()).hexdigest()
    with open(os.path.join(out, "manifest.json")) as h:
        manifest = json.load(h)
    manifest["resource_pack_sha1"] = hashlib.sha1(buffer.getvalue()).hexdigest()   # the server tells the client this sum
    manifest["outputs"]["resourcepack.zip"] = laid["resourcepack.zip"]
    with open(os.path.join(out, "manifest.json"), "w") as h:
        json.dump(manifest, h, indent=2, sort_keys=True, ensure_ascii=False)
        h.write("\n")
    print("laid over: %d files the engine has not read" % len(laid))
    with open(os.path.join(out, "laid-over.json"), "w") as h:
        json.dump({"look_only": True, "unread_by_the_engine": laid}, h, indent=1, sort_keys=True)


main(sys.argv[1])
