---
name: still-to-reel
description: Turns one still (a product photo, a static ad, a screenshot, a portrait) into 9:16 motion reels that stop the scroll: picks the motion (push-in, pan, parallax layers, reveal, text build), splits the image into layers when it needs depth, renders with a free script, keeps text in the Reels safe zone and labels anything AI-made. Use for "animate this image", "make a reel from this photo", "turn this static ad into video", "parallax", "Ken Burns", or when a winning static needs a video version.
when_to_use: animate this image, still to video, photo to reel, static ad to video, parallax, ken burns, motion poster, image to reel, product photo video, one image reel
argument-hint: "[image file] [hook line] [length, default 6 s]"
version: 0.1.0
---

# Still to reel

Load `../marketing-ground-rules/SKILL.md` first.

A winning static is a tested idea. Moving it is the cheapest new ad you'll make: same image,
same promise, a format the Reels and Stories feeds reward.

## Phase 1: pick the motion from the image

| The image has | Use | Why |
|---|---|---|
| One clear subject, busy background | **Parallax**: subject and background move at different speeds | Depth makes it look shot, not slid |
| A detail that sells (texture, screen, label) | **Push-in** to the detail | Moves the eye where the money is |
| A wide scene or a long screenshot | **Pan** along it | Reads the image for the viewer |
| A before and after | **Reveal**: wipe from one to the other | The change is the hook |
| Mostly words (a static ad) | **Text build**: line by line on the image | The copy is already proven |

Motion lasts 4 to 8 seconds and the hook is readable in the first second. One move per clip.
Two moves at once look like a template.

## Phase 2: layers (parallax only)

Cut the subject out with a free background remover (rembg or SAM), fill the hole in the
background with any inpainting tool, and save `fg.png` (with alpha) and `bg.png`. Check the
edges at 100%: halos and missing fingers are what make it look fake.

## Phase 3: render

```bash
python3 scripts/still_to_reel.py photo.jpg --move push --seconds 6 --text "A deck in 2 minutes" -o reel.mp4
python3 scripts/still_to_reel.py bg.png --fg fg.png --move parallax --seconds 6 -o reel.mp4
python3 scripts/still_to_reel.py screenshot.png --move pan -o reel.mp4 --safe-guide
```

It renders 1080×1920 at 30 fps with ffmpeg and keeps any text out of the top 14% and bottom 35%
of the frame. `--safe-guide` draws those lines on a preview so you can check the layout. Meta
publishes its own overlay for Stories and Reels: check against it before launch
([Meta Business Help](https://www.facebook.com/business/help/980593475366490)).

## Phase 4: make it a test, not a one-off

Make 3 versions with **different moves or hooks**, not the same move at 3 speeds, and hand
them to `ugc-test-plan` with the original static as the control.

## Honesty

- The product must look like the real product. Motion can add depth, never features.
- If a generator added people, hands or scenes that weren't in the photo, label it as AI-made
  and follow the platform's AI disclosure rules.

## Output

`./campaigns/still-to-reel/<name>-<date>/`: the 3 mp4s, the layer files, a preview with the safe
guide, and a one-line note per version (move, hook, length).

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Our best static ad is a phone showing the app on a desk. Make it a reel."

```markdown
A · push-in from desk to the phone screen, 6 s, hook "Your deck, before the meeting starts"
B · parallax: phone lifts off the desk, background drifts, 6 s, same hook
C · text build: the ad's 3 lines appear one by one over a slow push, 8 s
Control: the original static. Next: ugc-test-plan, 3 cells + control.
```

## What it won't do

- Invent product features, results or people that weren't in the brief.
- Render text you didn't approve. It uses your line or leaves a marked placeholder.
- Upload or launch. A person ships it.
