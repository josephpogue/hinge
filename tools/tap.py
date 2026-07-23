#!/usr/bin/env python3
"""Tap at pixel coordinates of the latest capture: tap.py PX PY

Re-locates the iPhone Mirroring window, converts capture-pixel coords to
screen points (Retina captures are 2x the window's point size), focuses the
app, and clicks with cliclick.
"""
import struct
import subprocess
import sys
import time
from pathlib import Path

from window import find

ROOT = Path(__file__).resolve().parent.parent


def capture_dims():
    with open(ROOT / "shots" / "latest.png", "rb") as f:
        f.seek(16)
        w, h = struct.unpack(">II", f.read(8))
    return w, h


def to_screen(px, py):
    win = find()
    if not win:
        sys.exit("iPhone Mirroring window not found")
    cw, ch = capture_dims()
    sx = win["x"] + px * (win["w"] / cw)
    sy = win["y"] + py * (win["h"] / ch)
    return round(sx), round(sy)


def focus():
    subprocess.run(
        ["osascript", "-e", 'tell application "iPhone Mirroring" to activate'],
        check=True,
    )
    time.sleep(0.6)


if __name__ == "__main__":
    px, py = int(sys.argv[1]), int(sys.argv[2])
    focus()
    x, y = to_screen(px, py)
    subprocess.run(["cliclick", f"c:{x},{y}"], check=True)
    print(f"tapped capture-px ({px},{py}) -> screen ({x},{y})")
