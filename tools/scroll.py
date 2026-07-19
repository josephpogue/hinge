#!/usr/bin/env python3
"""Scroll inside the iPhone Mirroring window: scroll.py [up|down] [amount]

Moves the cursor to the window center, then posts smooth scroll-wheel events
(negative = content scrolls down, like swiping up on the phone).
"""
import subprocess
import sys
import time

import Quartz

from tap import focus
from window import find


def scroll(direction="down", amount=8):
    win = find()
    if not win:
        sys.exit("iPhone Mirroring window not found")
    cx, cy = round(win["x"] + win["w"] / 2), round(win["y"] + win["h"] / 2)
    focus()
    subprocess.run(["cliclick", f"m:{cx},{cy}"], check=True)
    time.sleep(0.2)
    step = -3 if direction == "down" else 3
    for _ in range(amount):
        ev = Quartz.CGEventCreateScrollWheelEvent(
            None, Quartz.kCGScrollEventUnitLine, 1, step
        )
        Quartz.CGEventPost(Quartz.kCGHIDEventTap, ev)
        time.sleep(0.03)


if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "down"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    scroll(d, n)
    print(f"scrolled {d} x{n}")
