---
name: reel-music-mix
description: Picks background music for a reel or video ad by energy, beat and licence, and mixes it under the voice so no word gets buried: tempo match to cut pace, ducking, intro and outro moves, loudness targets and a licence check. Use for "which song for this reel", "background music", "trending audio", "is the music too loud", music bed, or a music library for a creator account.
when_to_use: background music, music for reel, trending audio, music bed, music too loud, sound mix, licensed music, original audio
argument-hint: "[video or script] [platform] [mood]"
version: 0.2.0
---

# Reel music mix

Load `../marketing-ground-rules/SKILL.md` first.

## Phase 1: pick by job, not by taste

| Edit | Music |
|---|---|
| Fast kinetic explainer | 110-128 BPM, punchy drums, cuts land on the beat |
| Calm explainer / tutorial | 80-100 BPM, soft keys or lo-fi, nothing with vocals |
| Founder / testimonial | warm, sparse, swells only at the turn |
| Skit / meme | the trend audio, if licensed for the account type |

Lyrics fight a talking head. Instrumental by default.

## Phase 2: the licence check

- Business accounts and ads: only commercially licensed tracks or the platform's commercial
  library. A trending sound on a personal account is not cleared for an ad.
- Log track, source, licence and link for every video.

## Phase 3: the mix

- Music ~11 LU under the voice for calm edits, ~8 LU for kinetic ones; voice always dominant.
- Duck 4-6 dB under speech, rise in gaps and the outro.
- Start on a downbeat at frame 0 or let the hook play dry for 1 s, then drop the bed.
- End on the music's own ending or a clean 0.5 s fade. Never cut mid-phrase.
- Final: -14 LUFS social, -16 LUFS ads, true peak ≤ -1.5 dBTP.

## Output

The track pick with two alternates and why, the licence line, and mix settings an editor can
paste.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Which music for this 22-second demo reel, and is it too loud?"

```markdown
Pick: an upbeat lo-fi track at ~100 BPM (cut pace 1 beat per 2 cuts). Licence: in the platform's
library for business accounts, cleared.
Mix: bed -24 LUFS under voice, ducked -6 dB on speech, voice master untouched. Current bed is
-17 LUFS and buries "two minutes" at 00:08.
```

## What it won't do

- Licence rules differ for business and creator accounts; it checks, but the account owner confirms.
- Taste is the person's call. It picks by job: energy, tempo, no lyrics under speech.
