<p align="center"><img src="assets/hero.svg" width="100%" alt="UGC Ad Factory by Chetna Sharma: UGC strategy briefs, hook research, creator outreach, creative test plans, AI avatar video and reel QA"></p>

# UGC Ad Factory

Open-source agent skills for **UGC strategy, creative testing, creator outreach and AI video**. Paid social runs on creative, so I treat creative like engineering: one audience truth, real product proof, a test that teaches something, and a QA pass before anything ships.

Written from running creative at [Runable](https://runable.com) and Bulba. Works in Claude Code, Cursor, Codex, Gemini CLI and Runable.

## Install

```bash
npx skills add chetnaio/ugc-ad-factory
```

| Where | How |
|---|---|
| **Runable** | Say *"install the skills from github.com/chetnaio/ugc-ad-factory"* in any chat |
| **Claude Code** | `/plugin marketplace add chetnaio/ugc-ad-factory` then `/plugin install ugc-ad-factory` |
| **Cursor · Codex · Gemini CLI** | `npx skills add chetnaio/ugc-ad-factory`, or copy a folder from `skills/` |

## The skills

| Skill | Ask your agent |
|---|---|
| [`ugc-strategy-brief`](skills/ugc-strategy-brief) | *"Write a UGC brief for our app. Audience: agency owners drowning in reporting."* |
| [`hook-signal-research`](skills/hook-signal-research) | *"Mine Reddit and the Meta Ad Library for hooks about cold email for founders."* |
| [`creator-fit-outreach`](skills/creator-fit-outreach) | *"Score these 12 creators for fit and draft a pitch for the top 3."* |
| [`ugc-test-plan`](skills/ugc-test-plan) | *"I have $3K and 3 concepts. Plan the test and tell me when to call a winner."* |
| [`ad-teardown-to-brief`](skills/ad-teardown-to-brief) | *"Tear down this competitor ad and rebuild it as our own brief."* |
| [`reel-edit-qa`](skills/reel-edit-qa) | *"Is this cut ready? Check pacing, captions, audio and safe zones."* |
| [`voice-first-avatar`](skills/voice-first-avatar) | *"The avatar's mouth drifts. Build a glitch timeline and tell me what to cover."* |
| [`thumbnail-packaging`](skills/thumbnail-packaging) | *"Title and thumbnail for my video on building a site in 10 minutes. Study the outliers first."* |
| [`still-to-reel`](skills/still-to-reel) | *"Our best static ad is a product photo. Turn it into 3 Reels with different moves."* |
| [`reel-music-mix`](skills/reel-music-mix) | *"Pick licensed music for this 30-second explainer and give me mix settings."* |
| [`marketing-ground-rules`](skills/marketing-ground-rules) | Loaded by every skill: the claim gate, data labels, nothing goes live without a person |
| [`brand-context`](skills/brand-context) | Your brand, audience and proof in one file every skill reads |

## Scripts

Plain Python, nothing to install.

| Script | What it does |
|---|---|
| `scripts/test_budget.py` | Spend per test cell and days needed: `--cpa 40 --conversions 20 --cells 6 --daily 300` |
| `scripts/glitch_timeline.py` | Merges logged avatar glitches into cover slots with frame handles |
| `scripts/thumb_check.py` | Your thumbnails next to the niche outliers at phone feed sizes, plus a greyscale contrast check |
| `scripts/still_to_reel.py` | One image to a 1080×1920 reel: push-in, pan or two-layer parallax, text kept in the safe zone |
| `scripts/claim_check.py` | Opens every linked source in a draft and checks the quote and numbers are really there |

## What these skills won't do

- Call an ad a winner from views alone.
- Copy another creator's face, voice, footage, music or story.
- Present an AI avatar as a real customer.
- Publish, spend or contact anyone. A person ships it.

## All packs

[pipeline-on-autopilot](https://github.com/chetnaio/pipeline-on-autopilot) · [get-cited-by-chatgpt](https://github.com/chetnaio/get-cited-by-chatgpt) · [outrank-anyone](https://github.com/chetnaio/outrank-anyone) · [google-ads-autopilot](https://github.com/chetnaio/google-ads-autopilot) · [meta-ads-autopilot](https://github.com/chetnaio/meta-ads-autopilot) · [fix-my-landing-page](https://github.com/chetnaio/fix-my-landing-page) · [one-person-marketing-team](https://github.com/chetnaio/one-person-marketing-team)

Made by [Chetna Sharma](https://github.com/chetnaio). MIT licensed.

<sub>UGC strategy · AI UGC · creative strategy · creative testing · hook research · creator outreach · influencer marketing · AI avatar video · YouTube thumbnails · image to video · lip sync · reel editing · Meta ads creative · TikTok ads · Claude skills · agent skills</sub>
