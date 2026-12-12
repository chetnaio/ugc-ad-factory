---
name: ad-teardown-to-brief
description: Breaks a reference ad (Meta Ad Library, TikTok, Reels, YouTube or a file) into its working parts (opening frame, tension, beat timing, proof, CTA, text layout, pacing) and rebuilds it as an original brief for your product, so you learn the mechanism without cloning the creative. Use when someone shares an ad and says "make one like this", "tear this down", "why does this ad work" or "remake this for us".
when_to_use: ad teardown, make one like this, remake this ad, competitor ad, reference ad, why does this ad work, ad library, swipe file
argument-hint: "[ad link or file] [our product]"
version: 0.2.0
---

# Ad teardown to brief

Load `../marketing-ground-rules/SKILL.md` first.

Copying an ad gets you their ad. Understanding why it works gets you yours.

## Phase 1: the teardown sheet

Watch it three times: sound off, sound on, then frame by frame on the first 3 seconds.

| Beat | Time | Visual | Words (spoken / on screen) | Job it does |
|---|---|---|---|---|
| Hook | 0.0-1.5 s | | | stops the scroll |
| Tension | | | | names the pain |
| Turn | | | | product enters |
| Proof | | | | shows it working |
| CTA | | | | the ask |

Also note: cut frequency (cuts per 10 s), caption style and position, where the face sits,
music energy, how long the product is on screen, and the format (talking head, split screen,
screen recording, skit, static).

Only write timings you measured. If you only have post text, say so.

## Phase 2: the mechanism, in one line

> It works because [audience] already believes [X], and the ad [shows / flips / proves] it by
> [mechanism] before second [N].

## Phase 3: rebuild as yours

Keep the mechanism and the pacing. Replace everything else: your audience's words, your real
product result, your proof, your creator, your offer. Run the deletion test on the result.

Check before handing off: no copied lines, music, footage, faces, logos or distinctive
layout that would make a viewer think it's the original brand.

## Output

`./campaigns/teardowns/<brand>-<date>.md`: teardown sheet, mechanism line, the original brief
and a short "what we kept / what we changed" table.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Tear down this ad and make one like it for us."

```markdown
Opening frame: hand slams laptop shut (0.0-0.8 s) · Tension: "3 a.m., deck due at 9" (0.8-2.5 s) ·
Proof: real screen, 12 slides appear (6-11 s) · CTA: spoken + on-screen, 13 s
Mechanism: a deadline panic resolved on screen in under 10 seconds.
Our brief: same mechanism, our own scene (founder on a train before a pitch), our real product recording.
```

## What it won't do

- Learns the mechanism, never the creative: no copied scripts, shots, music or likeness.
- Can't see the reference ad's results; long run time is only a hint.
