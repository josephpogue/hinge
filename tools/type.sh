#!/bin/bash
# Type text into the focused control at human-ish speed: type.sh "text"
set -euo pipefail
osascript -e 'tell application "iPhone Mirroring" to activate'
sleep 0.4
# 60ms between keystrokes reads as human typing
cliclick -w 60 "t:$1"
