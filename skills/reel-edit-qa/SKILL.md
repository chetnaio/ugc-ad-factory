---
name: reel-edit-qa
description: The editing grammar and pre-delivery check for vertical talking-head reels and video ads: voice as the clock, a hook in the first 2 seconds, a new visual beat every 1-4 seconds, word-timed captions in safe zones, real product proof, glitch covers, synced SFX and loudness targets. Use when editing or reviewing a reel, briefing an editor, or asking "is this cut ready".
when_to_use: edit a reel, review my edit, is this cut ready, captions, pacing, sfx, audio mix, talking head edit, video ad qa, brief an editor
argument-hint: "[video file or edit plan] [platform]"
version: 0.2.0
---

# Reel edit QA

Load `../marketing-ground-rules/SKILL.md` first.

## The grammar

1. **The real voice is the clock.** Never speed up, stretch or re-voice dialogue to fit an
   animation. Trim dead air over ~0.25 s without clipping words.
2. **Hook by 2 seconds.** Strongest line first, text on screen from frame 1, first visual
   change before 2 s.
3. **A new beat every 1-4 seconds,** on spoken words, never on a timer: punch-ins (100 → 115%),
   cuts to proof, a graphic. Motion over fades; no fades to black between sentences.
4. **Presenter stays the hero:** back on the face for roughly half the runtime.
5. **Captions on the word clock:** 2-4 words per chunk, keyword highlight, never before the
   word is said, never over eyes or mouth, clear of the bottom phone-UI band.
6. **Show every named thing:** the moment a tool, number or result is said, show the real
   capture. No fake UI, no invented metrics.
7. **Cover glitches, not audio:** hide lip-sync or framing faults with full-frame B-roll or
   proof, covering the whole shot plus a 2-frame handle. The voice runs untouched.
8. **Sound on every visual event:** pop on cards, click on UI, tick or ding on numbers.
   Skip whooshes; they read as template. Voice ≥ 6 dB over music; SFX peaks ~6 dB under voice.
9. **Loudness:** -14 LUFS for social reels, -16 LUFS for ad masters, true peak ≤ -1.5 dBTP.
10. **Clean close:** an uncluttered end card or a native "comment X" CTA, offer checked
    against today's campaign.

## The check before delivery

- Export: 1080×1920, H.264 yuv420p, AAC, 24 or 30 fps.
- Contact sheet at 2 fps and 5 stills at phone size (540×960): face crops, caption overlaps,
  joins.
- Word sync on 5 random captions.
- Loudness measured, not guessed (`ffmpeg -af ebur128`).
- One sound-on human watch. If nobody listened, the report says so.

## Output

`./campaigns/edits/<name>-qa.md`: pass/fail per line above with timestamps for every fail, and
the 3 fixes that matter most.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Is this cut ready?"

```markdown
FAIL, 3 fixes:
- 00:00-00:02 hook text appears at 1.4 s; move to frame 1.
- 00:11-00:15 no visual change for 4.2 s; add a punch-in or a proof cut.
- Loudness -11 LUFS; target -14 for Reels.
PASS: captions in safe zone, real product proof at 00:06, SFX on beat.
```

## What it won't do

- Checks the craft; it can't promise the reel performs.
- Needs the actual file (or a frame grab every second) to judge timing.
