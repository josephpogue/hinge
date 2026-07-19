#!/bin/bash
# Screenshot the iPhone Mirroring window to shots/latest.png (no shadow).
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p shots
id=$(.venv/bin/python tools/window.py | python3 -c 'import json,sys; print(json.load(sys.stdin)["id"])')
screencapture -x -o -l "$id" shots/latest.png
# report capture pixel dims so callers can map coordinates
python3 - <<'EOF'
import struct
with open("shots/latest.png", "rb") as f:
    f.seek(16)
    w, h = struct.unpack(">II", f.read(8))
print(f"shots/latest.png {w}x{h}")
EOF
