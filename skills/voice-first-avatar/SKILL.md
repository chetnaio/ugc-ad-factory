---
name: voice-first-avatar
description: A voice-first pipeline for AI avatar and talking-head videos: lock the voice master first, build word timings, generate video in short chunks synced to the voice, then audit lip sync into a glitch timeline the edit covers with B-roll. Use for AI avatar videos, lip sync problems, "the mouth doesn't match", avatar ads, voice-first video, or finding the glitches to hide.
when_to_use: ai avatar, avatar video, lip sync, lipsync glitches, talking avatar, voice first, avatar ad, motion control, glitch timeline
argument-hint: "[voice file or script] [avatar or reference video]"
version: 0.2.0
---

# Voice-first avatar

Load `../marketing-ground-rules/SKILL.md` first.

Most avatar videos fail because the picture leads and the voice gets bent to fit. Flip it:
the voice is locked first and never touched again.

## Phase 1: lock the voice master

- Generate or record line by line. Check every word against the script.
- Cap pauses at ~0.4 s, crossfade joins (10 ms), keep breaths: they're what sounds human.
- For a "recorded on a phone" feel: band-limit ~120 Hz-8 kHz, light presence lift near
  2.8 kHz, gentle 2.5:1 compression, a little room tone, -16 LUFS.
- Export the master and word timings (ASR on the master, aligned to the approved script).
  From here on, the master is read-only.

## Phase 2: chunk the picture to the voice

- Split at sentence or breath boundaries into 3-5 s chunks; never cut mid-word.
- Generate each chunk from the same reference frame, outfit and light.
- If a chunk runs long or short, time-stretch the **video** to its voice window. The audio
  is never stretched.
- Shift video ~2 frames late if lips lead the sound.

## Phase 3: the glitch timeline

Watch every chunk at full size and log:

| Start | End | Type | Severity | Cover with |
|---|---|---|---|---|
| | | lip drift / teeth / hands / eye / morph | 1-3 | B-roll, proof, graphic |

Run `python3 scripts/glitch_timeline.py glitches.csv --handle 2 --fps 30` to merge
overlapping ranges, add handles and list the cover slots.

## Phase 4: cover and re-audit

Cover whole shots, never just the mouth. Re-watch every join. Then hand the cut to
`reel-edit-qa`.

## Never

Present an avatar as a real customer, or clone a real person's face or voice without their
written consent. Follow each platform's AI-content disclosure.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "The avatar's mouth doesn't match. Find the glitches."

```markdown
Voice master locked (00:31, -16 LUFS). 12 chunks timed to it.
Glitch timeline:
| Time | Issue | Cover |
| 00:04.2-00:05.0 | lips lag on "two minutes" | cut to screen proof |
| 00:18.6-00:19.3 | teeth blur | B-roll of the deck |
Re-audit after covers: 0 visible glitches.
```

## What it won't do

- The voice master is never retimed to fit the picture; the picture fits the voice.
- AI avatars demonstrate; they never pose as real customers, and platform AI labels are followed.
