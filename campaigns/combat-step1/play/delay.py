#!/usr/bin/env python3
"""Real delay on one machine: a door to a game server that makes everybody who comes through it far away.

    python3 delay.py --to 127.0.0.1:25565 25566:50 25567:100

opens a door on port 25566 that adds 50 ms each way (a round trip of 100 ms) and one on 25567 that adds 100 ms each way (200 ms). Whoever joins by a door
has its delay; whoever joins the server's own port has none. Every byte waits the same fixed time and leaves in the order it came; nothing is slowed down
otherwise. 25567:100:30 makes the line unsteady as well: what is sent waits up to 30 ms more, each time by chance, and never overtakes what was sent before it, and any number of players may use a door at once. Ctrl-C closes the doors. Python's own library only."""
import argparse
import queue
import random
import socket
import sys
import threading
import time


def carry(source, sink, delay, tell=None, name="", jitter=0.0):
    """Takes bytes from `source` as they come and gives each to `sink` when `delay` seconds, and by chance up to `jitter` more, have gone by since it came."""
    waiting = queue.Queue()

    def give():
        while True:
            due, data = waiting.get()
            rest = due - time.perf_counter()
            if rest > 0:
                time.sleep(rest)
            try:
                if data is None:
                    sink.shutdown(socket.SHUT_WR)
                    return
                sink.sendall(data)
            except OSError:
                return
    threading.Thread(target=give, daemon=True).start()
    while True:
        try:
            data = source.recv(65536)
        except OSError:
            data = b""
        now = time.perf_counter()
        if tell and data:
            tell(name, now, data)
        waiting.put((now + delay + random.random() * jitter, data or None))     # one thread gives them in turn, so a later one waits for an earlier one
        if not data:
            return


def one(client, server, delay, tell=None, jitter=0.0):
    try:
        onward = socket.create_connection(server, 10)
        onward.settimeout(None)
    except OSError as why:
        print("no server at %s:%d: %s" % (*server, why), file=sys.stderr)
        client.close()
        return
    for s in (client, onward):
        s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    ways = [threading.Thread(target=carry, args=(a, b, delay, tell, n, jitter), daemon=True) for a, b, n in ((client, onward, "to server"), (onward, client, "to client"))]
    for w in ways:
        w.start()
    for w in ways:
        w.join()
    time.sleep(delay + 1)
    client.close()
    onward.close()


def door(port, server, delay, host="0.0.0.0", tell=None, jitter=0.0):
    """Opens one door and serves it in the background."""
    listening = socket.socket()
    listening.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    listening.bind((host, port))
    listening.listen(16)

    def serve():
        while True:
            client, _ = listening.accept()
            threading.Thread(target=one, args=(client, server, delay, tell, jitter), daemon=True).start()
    threading.Thread(target=serve, daemon=True).start()
    print("port %d: %g ms each way, a round trip %g ms longer" % (port, delay * 1000, delay * 2000) + (", and up to %g ms more each way by chance" % (jitter * 1000) if jitter else ""), flush=True)


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--to", default="127.0.0.1:25565", help="the server, host:port")
    a.add_argument("doors", nargs="+", metavar="PORT:MS[:JITTER]", help="a port, the milliseconds it adds each way, and how many more it may add by chance")
    args = a.parse_args()
    host, port = args.to.rsplit(":", 1)
    for d in args.doors:
        p, ms, more = (d + ":0").split(":")[:3]
        door(int(p), (host, int(port)), float(ms) / 1000, jitter=float(more) / 1000)
    try:
        threading.Event().wait()
    except KeyboardInterrupt:
        pass
