# hinge

AI wingman for Hinge, driven through macOS iPhone Mirroring.

A Claude Code session in this repo watches the mirrored iPhone screen, reads
each Hinge profile, and sends a like with a witty opener. Full-auto, capped,
paced, and logged. No paid APIs: the brain is the Claude Code session itself.

## How it works

iPhone Mirroring puts the locked phone's screen in a Mac window. The loop:

1. `tools/window.py` finds the mirroring window (id + bounds via Quartz)
2. `tools/capture.sh` screenshots just that window to `shots/latest.png`
3. Claude Reads the screenshot and decides: scroll, like, comment, or skip
4. `tools/tap.py` / `tools/type.sh` / `tools/scroll.py` execute the action;
   macOS forwards it to the phone as real touches
5. Every action lands in `sessions/<date>.jsonl` with a screenshot ref

Coordinates are capture pixels; `tap.py` re-locates the window and converts
through the Retina scale on every tap, so a moved window can't misclick.

## Setup

- macOS Sequoia with iPhone Mirroring connected (phone locked, nearby)
- `brew install cliclick`
- `python3 -m venv .venv && .venv/bin/pip install pyobjc-framework-Quartz`
- Terminal needs Screen Recording + Accessibility permissions
  (System Settings → Privacy & Security)

## Usage

Open iPhone Mirroring with Hinge on screen, start a Claude Code session in
this repo, and ask it to run a swipe session. Keep hands off the mouse while
it acts; picking up and unlocking the phone pauses mirroring instantly
(that's the kill switch).

Verified end to end 2026-07-18: like + comment sent through the full flow,
including handling Hinge's "Send a Rose instead?" interstitial.

## Status

- [x] Toolkit: window finder, capture, tap, type, scroll
- [x] First live like + comment
- [ ] `CLAUDE.md` operator manual for the session loop
- [ ] `VOICE.md` persona (tone, sample openers, hard no-gos)
- [ ] `config.yaml` (daily cap 8, 20-90s pacing)
- [ ] runlog events for Mission Control
- [ ] Full multi-profile session loop

Design spec: `docs/superpowers/specs/2026-07-18-hinge-swiper-design.md`

Private, personal-use automation for Joseph's own account. Heads-up: Hinge's
ToS prohibits automation; the cap and human pacing reduce but don't remove
ban risk.
