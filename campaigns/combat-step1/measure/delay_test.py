"""Measures the delay the doors of `play/delay.py` add: an echo server behind doors of 0, 50 and 100 ms, 300 one-byte round trips each, 4 connections at once, and the order of a megabyte."""
import os
import socket
import statistics
import sys
import threading
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "play"))
from delay import door


def echo(c):
    c.setsockopt(6, 1, 1)
    while True:
        d = c.recv(65536)
        if not d:
            return
        c.sendall(d)


back = socket.create_server(("127.0.0.1", 0))
threading.Thread(target=lambda: [threading.Thread(target=echo, args=(back.accept()[0],), daemon=True).start() for _ in iter(int, 1)], daemon=True).start()
for base, ms in ((25961, 0), (25962, 50), (25963, 100)):
    door(base, back.getsockname(), ms / 1000, "127.0.0.1")
    trips, orders = [], []

    def run(n):
        c = socket.create_connection(("127.0.0.1", base))
        c.setsockopt(6, 1, 1)
        for _ in range(n):
            t = time.perf_counter()
            c.sendall(b"x")
            c.recv(1)
            trips.append((time.perf_counter() - t) * 1000)
        sent = os.urandom(1 << 20)
        threading.Thread(target=c.sendall, args=(sent,), daemon=True).start()
        got = b""
        while len(got) < len(sent):
            got += c.recv(65536)
        orders.append(got == sent)
    ts = [threading.Thread(target=run, args=(75,)) for _ in range(4)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    print("%3d ms each way: %d round trips, median %.1f ms, least %.1f, most %.1f; in order %s" % (ms, len(trips), statistics.median(trips), min(trips), max(trips), all(orders)))
