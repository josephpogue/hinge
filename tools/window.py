#!/usr/bin/env python3
"""Locate the iPhone Mirroring window. Prints JSON: {id, x, y, w, h}."""
import json
import sys

import Quartz


def find():
    wins = Quartz.CGWindowListCopyWindowInfo(
        Quartz.kCGWindowListOptionOnScreenOnly
        | Quartz.kCGWindowListExcludeDesktopElements,
        Quartz.kCGNullWindowID,
    )
    for w in wins:
        if (
            w.get("kCGWindowOwnerName") == "iPhone Mirroring"
            and w.get("kCGWindowLayer", 1) == 0
        ):
            b = w["kCGWindowBounds"]
            return {
                "id": int(w["kCGWindowNumber"]),
                "x": float(b["X"]),
                "y": float(b["Y"]),
                "w": float(b["Width"]),
                "h": float(b["Height"]),
            }
    return None


if __name__ == "__main__":
    w = find()
    if not w:
        print(json.dumps({"error": "iPhone Mirroring window not found - is it open and connected?"}))
        sys.exit(1)
    print(json.dumps(w))
