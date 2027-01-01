"""The functions being written, and the few ways every part writes a line."""
import json
import os
import shutil

NAME = "combat-step1"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = {}
ONE = ",limit=1,sort=arbitrary]"


def f(x):
    s = ("%.4f" % x).rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def flat(lines):
    return [x for l in lines for x in ([l] if isinstance(l, str) else flat(l))]


def call(name):
    return "function %s:fight/%s" % (NAME, name)


def fn(name, *lines):
    FILES.setdefault(name, []).extend(flat(lines))
    return call(name)


def at_t(score, t, *cmds):
    when = "%d" % t if isinstance(t, int) else "%s..%s" % tuple("" if x is None else x for x in t)
    return ["execute if score %s matches %s run %s" % (score, when, c) for c in flat(cmds)]


def sound(name, volume=1.0, pitch=1.0, who="@a", channel="player"):
    return "playsound minecraft:%s %s %s ~ ~1 ~ %s %s" % (name, channel, who, f(volume), f(pitch))


def say(text, colour):
    """A word under the middle of the screen, for the one it happens to."""
    return ["title @s times 0 8 5", "title @s subtitle %s" % json.dumps({"text": text, "color": colour}, ensure_ascii=False), 'title @s title ""']


def touch(point, half, then):
    """Runs `then` if this body comes within `half` of a point (a cube about it), and looks no further."""
    a, b = half, 1 - 2 * half
    return "execute positioned ^%s ^%s ^%s positioned ~-%s ~-%s ~-%s if entity @s[dx=0,dy=0,dz=0] positioned ~-%s ~-%s ~-%s if entity @s[dx=0,dy=0,dz=0] run return run %s" % (
        *map(f, point), f(a), f(a), f(a), f(b), f(b), f(b), then)


def dump(path, value):
    path = os.path.join(ROOT, "beyond", *path) if path[0] != ".." else os.path.join(ROOT, "beyond", "@", *path[1:])
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as h:
        json.dump(value, h, indent=1, ensure_ascii=False)
        h.write("\n")


def clear():
    for d in ("content", "beyond", "pack"):
        shutil.rmtree(os.path.join(ROOT, d), ignore_errors=True)


def write():
    for name, lines in FILES.items():
        path = os.path.join(ROOT, "beyond", "function", "fight", name + ".mcfunction")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as h:
            h.write("\n".join(lines) + "\n")
    return len(FILES), sum(map(len, FILES.values()))
