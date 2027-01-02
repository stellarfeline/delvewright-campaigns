"""The hands of a measurement: the server's console, the client's keys and mouse, its screen, and what `wire.py` wrote down."""
import os
import re
import socket
import struct
import subprocess
import time

HOME = os.environ.get("HOME_DIR", os.path.expanduser("~/dw/combat-step1"))
NS, WHO = os.environ.get("NS", "combat-step1"), "Cam"
now = time.perf_counter


class Console:
    def __init__(s, port=int(os.environ.get("RCON", 25752))):
        s.k = socket.create_connection(("127.0.0.1", port))
        s.k.setsockopt(6, 1, 1)
        s.i = 0
        s("x", 3)

    def __call__(s, c, t=2):
        s.i += 1
        b = c.encode()
        s.k.sendall(struct.pack("<iii", 10 + len(b), s.i, t) + b + b"\0\0")

        def rd(n):
            o = b""
            while len(o) < n:
                o += s.k.recv(n - len(o))
            return o
        n, = struct.unpack("<i", rd(4))
        return rd(n)[8:-2].decode()

    def sc(s, what, who=WHO):
        m = re.search(r"has (-?\d+)", s("scoreboard players get %s %s" % (who, what)))
        return int(m[1]) if m else None

    def put(s, what, v, who=WHO):
        s("scoreboard players set %s %s %d" % (who, what, v))

    def choose(s, **c):
        for k, v in c.items():
            s("execute as %s run function %s:fight/choose/%s_%d" % (WHO, NS, k, v))

    def rest(s):
        """Free, rested and steady, with the post asleep."""
        s("execute as %s run function %s:fight/free" % (WHO, NS))
        s.put("cs_stam", 100), s.put("cs_idle", 99), s.put("cs_steady", 0), s.put("cs_want", 0)


class Hands:
    """One shell kept open in the client's container, so that a key is a line and not a process."""
    def __init__(s, display=":7"):
        s.cid = open(HOME + "/ccid").read().strip()
        s.p = subprocess.Popen(["docker", "exec", "-i", s.cid, "bash"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)
        s.sh("export DISPLAY=" + display)

    def sh(s, line):
        s.p.stdin.write(line + "; echo .\n")
        s.p.stdin.flush()
        s.p.stdout.readline()

    def down(s, *k): s.sh("xdotool keydown " + " keydown ".join(k))
    def up(s, *k): s.sh("xdotool keyup " + " keyup ".join(k))

    def tap(s, k, t=0.08):
        s.down(k)
        time.sleep(t)
        s.up(k)

    def click(s, b=1, t=0.06):
        s.sh("xdotool mousedown %d" % b)
        time.sleep(t)
        s.sh("xdotool mouseup %d" % b)

    def grab(s, name): s.sh("import -window root /k/shots/%s.png" % name)


class Wire:
    """The packets since a moment: [(time, way, what, content)]."""
    def __init__(s, path=HOME + "/wire.log"):
        s.path = path
        s.at = os.path.getsize(path)

    def mark(s):
        s.at = os.path.getsize(s.path)

    def read(s):
        with open(s.path) as h:
            h.seek(s.at)
            out = []
            for l in h:
                p = l.rstrip("\n").split(" ", 4)
                if len(p) >= 4:
                    out.append((float(p[0]), p[2], p[3], p[4] if len(p) > 4 else ""))
            return out


def film(h, name, seconds, before=None):
    """Takes the screen as often as it can for so long while `before` runs, and returns [(time, file)]."""
    d = "/k/shots/%s" % name
    s = subprocess.Popen(["docker", "exec", h.cid, "bash", "-c", "export DISPLAY=:7; rm -rf %s; mkdir -p %s; e=$(($(date +%%s%%N)+%d)); i=100; while [ $(date +%%s%%N) -lt $e ]; do xwd -root -silent > %s/$i.xwd; cat /proc/uptime > %s/$i.t; i=$((i+1)); done" % (
        d, d, int(seconds * 1e9), d, d)])
    time.sleep(0.25)
    if before:
        before()
    s.wait()
    at = HOME + "/shots/%s/" % name
    return sorted((float(open(at + f).read().split()[0]), at + f[:-2] + ".xwd") for f in os.listdir(at) if f.endswith(".t"))


def sheet(h, files, out, tile="4x", crop="854x480+0+0", size="420x"):
    """A sheet of the named pictures, in order."""
    names = " ".join(f.replace(HOME, "/k") for f in files)
    h.sh("montage %s -crop %s +repage -tile %s -geometry %s+2+2 /k/shots/%s.jpg" % (names, crop, tile, size, out))
