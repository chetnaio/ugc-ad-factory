---
name: thumbnail-packaging
description: Packages a video so people click: studies what the outliers in your niche put on their thumbnails and titles right now, turns that into 3 genuinely different title + thumbnail concepts, checks each at the size people actually see it on a phone, and sets up a proper test. Covers YouTube thumbnails, Shorts and Reels covers. Use for "make a thumbnail", "why is my CTR low", "title and thumbnail ideas", "packaging", "cover for this reel", or before any upload.
when_to_use: thumbnail, youtube thumbnail, title ideas, packaging, low ctr, reel cover, shorts cover, test and compare, a/b test thumbnail, click-through rate
argument-hint: "[video topic or file] [channel or niche] [current CTR, optional]"
version: 0.1.1
---

# Thumbnail packaging

Load `../marketing-ground-rules/SKILL.md` first.

The video doesn't get watched if the package doesn't get clicked. Title and thumbnail are one
idea, made before the edit, not a screenshot grabbed after it.

## Phase 1: read the niche, not your gut

Pull 20 to 30 recent videos (last 90 days) from 5 to 8 channels your viewer also watches.
Score each as an **outlier**: views ÷ that channel's median views over its last 20 uploads.
Only study the ones at 3× or more. A big channel's average video teaches you nothing.

For each outlier, log:

| Video | Outlier × | Focal point | Face + emotion | Words on image | Title promise | Colour / contrast |
|---|---|---|---|---|---|---|

Then write the pattern in one line, e.g. "outliers show the result, not the person; 0 to 3
words; one bright object on a dark background".

## Phase 2: one promise, then 3 different concepts

Write the promise first: what the viewer gets, in under 8 words. Then 3 concepts that sell
that promise in **different ways**, not 3 colour swaps:

1. **Result:** the after state, as big as possible.
2. **Tension:** the before/after, the mistake, the "this vs this".
3. **Person:** a face with one clear emotion reacting to the thing.

Rules for each:
- One focal point. If you have to explain where to look, it's two thumbnails.
- 0 to 3 words, and never the title repeated. The image and the title do different jobs.
- Big contrast between subject and background. Check it in greyscale.
- The title finishes the thought the image starts. Under about 60 characters so it isn't cut.

## Phase 3: the phone check

Run `python3 scripts/thumb_check.py ours_*.jpg --vs outliers/*.jpg`. It makes a sheet at feed
sizes (as small as the phone home feed and suggested column) next to the outliers, plus a
greyscale row. If you can't read the words or find the focal point at the smallest size, fix
it before anything else.

Specs to hit (check the current help pages before you export):
- YouTube thumbnail: 1280×720, 16:9, under 2 MB ([YouTube Help](https://support.google.com/youtube/answer/72431)).
- Reels and Shorts cover: 1080×1920, with the title and subject inside the centre 3:4 area so
  the profile grid crop still works.
- Shorts now take an uploaded custom thumbnail (9:16) in YouTube Studio: Content, Shorts tab,
  Thumbnail, Upload file. The channel must be verified ([YouTube Help](https://support.google.com/youtube/answer/72431)).

## Phase 4: test it properly

YouTube Studio's Test & Compare runs up to 3 titles and thumbnails against each other and picks
by watch time, not clicks ([YouTube Help](https://support.google.com/youtube/answer/16391400)).
Use the 3 concepts from Phase 2. Don't call it before the test finishes, and log the winner's
pattern so the next video starts from it.

No test available (Reels, small channel)? Compare first-48-hour views to your own median and
write it down as a hint, not a winner.

## Output

`./campaigns/packaging/<video>-<date>.md`: outlier table, the pattern line, the promise,
3 concepts (title + thumbnail brief or files), the phone-check sheet and the test plan.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Thumbnail and title for my video on building a landing page with AI in 10 minutes."

```markdown
Pattern (7 outliers, 3.1-9.4×): finished page on a laptop, timer in the corner, 0-2 words.
Promise: a real landing page in 10 minutes.
A · Result: the finished page, huge, "10 MIN" timer · Title: I built a landing page before my coffee got cold
B · Tension: blank page vs finished page split · Title: From blank page to live site in 10 minutes
C · Person: shocked face, page glowing behind · Title: This AI built my landing page (I timed it)
Phone check: B's split is unreadable at the smallest size → make the finished side 70% of the frame.
Test: A vs B vs C in Test & Compare.
```

## What it won't do

- Promise something the video doesn't deliver. A misleading package loses the watch time it bought.
- Copy another creator's thumbnail, face or layout. It learns the pattern, then makes yours.
- Know your CTR. It reads what you give it and says when a number is missing.
