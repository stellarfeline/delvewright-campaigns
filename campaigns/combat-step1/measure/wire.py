"""Doors that write down what passes, at the client's end of the delay: python3 wire.py <server port> <log> PORT:MS ...

One line a packet that matters: the time (the machine's steady clock), the door, the way, the packet, its content. The time of a packet to the server is when the
client sent it; that of a packet to the client is when it reached the door from the server, so the client has it the door's delay later."""
import os
import struct
import sys
import threading
import zlib

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "play"))
import delay

UP = {0x1d: "pos", 0x1e: "poslook", 0x1f: "look", 0x20: "still", 0x28: "action", 0x2a: "input", 0x3c: "swing", 0x40: "use", 0x00: "teleported"}
DOWN = {0x46: "teleport", 0x47: "rotate", 0x63: "velocity", 0x65: "xp", 0x81: "attributes", 0x14: "slot", 0x6e: "subtitle", 0x30: "login", 0x19: "hurt", 0x01: "spawn"}
log = open(sys.argv[2], "a", buffering=1)
lock = threading.Lock()


def varint(b, i):
    v = s = 0
    while True:
        if i >= len(b):
            return None, i
        c = b[i]
        i += 1
        v |= (c & 127) << s
        s += 7
        if not c & 128:
            return v, i


def packed(b, i):
    """The game's packed vector: two flag bits of a scale, fifteen bits an axis, and the rest of the scale after it."""
    a = b[i]
    if a == 0:
        return 0.0, 0.0, 0.0
    v = struct.unpack(">I", b[i + 2:i + 6])[0] << 16 | b[i + 1] << 8 | a
    scale = a & 3
    if a & 4:
        scale |= varint(b, i + 6)[0] << 2
    return tuple((min((v >> s) & 32767, 32766) * 2 / 32766 - 1) * scale for s in (3, 18, 33))


class Talk:
    """One connection: whether frames are packed yet, and whether the two are playing yet."""
    def __init__(self, name):
        self.name, self.packed, self.acks, self.me = name, False, 0, None
        self.held = {"to server": b"", "to client": b""}

    def __call__(self, way, now, data):
        b = self.held[way] + data
        while True:
            n, i = varint(b, 0)
            if n is None or len(b) < i + n:
                break
            self.frame(way, now, b[i:i + n])
            b = b[i + n:]
        self.held[way] = b

    def frame(self, way, now, p):
        if self.packed:
            n, i = varint(p, 0)
            p = zlib.decompress(p[i:]) if n else p[i:]
        k, i = varint(p, 0)
        p = p[i:]
        if self.acks < 2:
            if way == "to client" and self.acks == 0 and k == 3 and not self.packed:
                self.packed = True
            elif way == "to server" and k == 3:
                self.acks += 1
            return
        name = (UP if way == "to server" else DOWN).get(k)
        if not name:
            return
        say = ""
        if name in ("pos", "poslook"):
            say = "%.4f %.4f %.4f %d" % (*struct.unpack(">ddd", p[:24]), p[-1] & 1)
        elif name == "input":
            say = str(p[0])
        elif name == "action":
            say = str(varint(p, 0)[0])
        elif name == "login":
            self.me = struct.unpack(">i", p[:4])[0]
            say = str(self.me)
        elif name in ("velocity", "attributes", "hurt"):
            who, i = varint(p, 0)
            if who != self.me:
                return
            say = "%.4f %.4f %.4f" % packed(p, i) if name == "velocity" else ""
        elif name == "spawn":
            i = varint(p, 0)[1] + 16
            say = str(varint(p, i)[0])
        elif name == "teleport":
            i = varint(p, 0)[1]
            say = "%.4f %.4f %.4f" % struct.unpack(">ddd", p[i:i + 24])
        elif name == "rotate":
            say = "%.2f %d %.2f %d" % struct.unpack(">fBfB", p[:10])
        elif name == "xp":
            say = "%.4f" % struct.unpack(">f", p[:4])
        with lock:
            log.write("%.5f %s %s %s %s\n" % (now, self.name, "up" if way == "to server" else "down", name, say))


def door(port, ms, server):
    # `delay.door` has one listener for a door; here each connection is its own talk, told apart by the thread that carries it
    talks, real = [], delay.one

    def one(client, to, wait, tell=None):
        real(client, to, wait, Talk(str(tell)))
    delay.one = one
    delay.door(port, ("127.0.0.1", server), ms / 1000, "127.0.0.1", tell=port)


for d in sys.argv[3:]:
    p, ms = d.split(":")
    if delay.one.__module__ == "delay":
        door(int(p), float(ms), int(sys.argv[1]))
    else:
        delay.door(int(p), ("127.0.0.1", int(sys.argv[1])), float(ms) / 1000, "127.0.0.1", tell=int(p))
threading.Event().wait()
