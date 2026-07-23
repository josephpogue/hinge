# hinge: AI wingman through iPhone Mirroring - design spec

Date: 2026-07-18
Status: approved (decisions locked via Lavish brainstorm, 2026-07-18)

## Goal

Recreate the "AI swiping for me on Hinge" setup from the r/ClaudeAI video: an AI
agent that reads Hinge profiles on Joseph's iPhone and sends likes with witty
openers, fully automatically. The phone is controlled from the Mac through
macOS iPhone Mirroring; the brain is a Claude Code session running in this repo
on Joseph's Claude subscription (no paid API).

## Current state

Empty repo. The Mac is verified ready: macOS Sequoia 15.7.7, iPhone
Mirroring.app installed, `screencapture` and `osascript` present, `gh`
authenticated as josephpogue. Missing: `cliclick` (brew install), Screen
Recording + Accessibility permissions for the terminal (one-time TCC prompts).

## Locked decisions

| Decision | Choice |
|---|---|
| Loop driver | Claude Code session drives the loop live, in-repo |
| Autonomy | Full-auto: swipes and sends without per-comment approval |
| Scope | Like + witty opener comment only (video parity) |
| Voice | `VOICE.md` persona file Joseph edits (tone, examples, hard no-gos) |
| Repo | Private, josephpogue/hinge |

Explicitly out of scope for v1: judging fit / skipping profiles selectively,
replying to existing chats, headless `claude -p` driver (all phase 2 candidates).

## How it works

iPhone Mirroring beams the locked iPhone's screen into a Mac window with Hinge
open. The loop:

1. `tools/window.py` resolves the iPhone Mirroring window id and bounds from
   the Quartz window list.
2. `tools/capture.sh` screenshots just that window (`screencapture -l <id>`)
   to `shots/latest.png`.
3. The Claude Code session Reads the screenshot: photos, prompts, screen state.
4. It drafts an opener obeying `VOICE.md`, then acts through `tools/tap.py`
   (image coords -> screen coords -> cliclick), `tools/type.sh` (focus window,
   human-paced keystrokes), and `tools/scroll.sh` (scroll/swipe gestures).
   macOS forwards clicks and keystrokes to the phone as real touches.
5. Every action is appended to `sessions/<run>.jsonl` (profile seen, action,
   comment text, screenshot ref). Runs emit `runlog` start/progress/done events
   so Mission Control tracks them.
6. A randomized human-paced delay passes; loop continues to the next profile
   until the daily cap.

Coordinate safety: the window is re-located immediately before every tap, so a
moved window changes the mapping instead of clicking into the wrong app.

## Repo layout

```
hinge/
├── CLAUDE.md          operator manual: how a session runs the loop, tool usage, guardrails
├── VOICE.md           Joseph's voice: tone, sample openers, hard no-gos
├── config.yaml        daily cap (8), delay range (20-90s), typing speed
├── tools/
│   ├── window.py      iPhone Mirroring window id + bounds (Quartz window list)
│   ├── capture.sh     window screenshot -> shots/latest.png
│   ├── tap.py         image coords -> screen coords -> cliclick, re-locate per tap
│   ├── type.sh        focus window + human-paced keystrokes
│   └── scroll.sh      scroll and swipe gestures
├── sessions/          per-run JSONL logs (gitignored, personal data)
├── shots/             working screenshots (gitignored)
└── docs/superpowers/specs/   this spec + the implementation plan
```

Python needs the Quartz bindings (`pyobjc-framework-Quartz`) in a repo-local
`.venv`; everything else is stock macOS plus `cliclick`.

## Guardrails (full-auto, so these are the valves)

- **Hard daily cap**: default 8 likes (Hinge free-tier allowance) in
  `config.yaml`; the loop refuses to pass it, counting likes across all runs
  in a calendar day from the session logs.
- **Human pacing**: randomized 20-90s between profiles, human-speed typing.
- **VOICE.md no-gos**: hard rules applied at draft time (topics never to joke
  about, photo types never to comment on).
- **Full audit trail**: every sent like logged with comment text + screenshot;
  runlog events for Mission Control.
- **Kill switches**: Ctrl-C the session, or pick up and unlock the phone
  (mirroring pauses instantly).

## Error handling

- Capture returns an unexpected screen (notification, app switch, connection
  lost): the loop stops acting, logs the state, and waits/retries capture
  rather than tapping blind.
- Mirroring disconnects mid-run: session ends cleanly with `runlog error` and
  a summary of what was completed.
- Tap lands wrong (screen state after action does not match expectation): back
  out with the phone's back gesture, log the miss, skip that profile.

## Build order (each step gates the next)

1. **Capture smoke test**: prove the mirroring window screenshots with real
   content on this Mac (the one unproven assumption; needs Screen Recording
   permission).
2. **Tap calibration**: image-to-screen coordinate mapping verified on a
   harmless screen (Notes app); `cliclick` installed, Accessibility granted.
3. **Dry-run session**: full loop against Hinge Discover, decisions and drafted
   openers logged, nothing sent. Calibrates mechanics and voice.
4. **First live session**: full-auto with Joseph watching, then it's his.

## Testing

The build-order gates ARE the tests: each stage is verified end-to-end against
the real mirrored phone before the next stage starts (per the "reproduce end to
end" working rule). No unit-test suite for v1; the toolkit scripts are small
and their failure modes are visible in the session log.

## Risks (accepted)

- **Hinge ToS bans automation.** Cap, pacing, and human-like behavior reduce
  ban odds; risk accepted with eyes open.
- **Mirroring constraints.** Phone must be locked, nearby, same Apple ID;
  unlocking the phone pauses the session.
- **Full-auto sends without review.** Control points are VOICE.md before the
  run and sessions/ logs after.
