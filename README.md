<p align="center"><img src="assets/hero.svg" width="100%" alt="Creative and UGC engineering skills by Chetna Sharma: UGC strategy briefs, hook research, creator outreach, creative test plans, AI avatar video and reel QA"></p>

# Creative & UGC Engineering Skills

Open-source agent skills for **UGC strategy, creative testing, creator outreach and AI video**. Paid social runs on creative, so I treat creative like engineering: one audience truth, real product proof, a test that teaches something, and a QA pass before anything ships.

Written from running creative at [Runable](https://runable.com) and Bulba. Works in Claude Code, Cursor, Codex, Gemini CLI and Runable.

## Install

```bash
npx skills add pengirlchetna/creative-ugc-engineering-skills
```

| Where | How |
|---|---|
| **Runable** | Say *"install the skills from github.com/pengirlchetna/creative-ugc-engineering-skills"* in any chat |
| **Claude Code** | `/plugin marketplace add pengirlchetna/creative-ugc-engineering-skills` then `/plugin install creative-ugc-engineering-skills` |
| **Cursor · Codex · Gemini CLI** | `npx skills add pengirlchetna/creative-ugc-engineering-skills`, or copy a folder from `skills/` |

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
| [`reel-music-mix`](skills/reel-music-mix) | *"Pick licensed music for this 30-second explainer and give me mix settings."* |
| [`marketing-ground-rules`](skills/marketing-ground-rules) | Loaded by every skill: the claim gate, data labels, nothing goes live without a person |
| [`brand-context`](skills/brand-context) | Your brand, audience and proof in one file every skill reads |

## Scripts

Plain Python, nothing to install.

| Script | What it does |
|---|---|
| `scripts/test_budget.py` | Spend per test cell and days needed: `--cpa 40 --conversions 20 --cells 6 --daily 300` |
| `scripts/glitch_timeline.py` | Merges logged avatar glitches into cover slots with frame handles |
| `scripts/claim_check.py` | Opens every linked source in a draft and checks the quote and numbers are really there |

## What these skills won't do

- Call an ad a winner from views alone.
- Copy another creator's face, voice, footage, music or story.
- Present an AI avatar as a real customer.
- Publish, spend or contact anyone. A person ships it.

## All packs

[gtm-engineering-skills](https://github.com/pengirlchetna/gtm-engineering-skills) · [aeo-skills](https://github.com/pengirlchetna/aeo-skills) · [seo-skills](https://github.com/pengirlchetna/seo-skills) · [google-ads-skills](https://github.com/pengirlchetna/google-ads-skills) · [meta-ads-skills](https://github.com/pengirlchetna/meta-ads-skills) · [cro-skills](https://github.com/pengirlchetna/cro-skills) · [growth-skills](https://github.com/pengirlchetna/growth-skills)

Made by [Chetna Sharma](https://github.com/pengirlchetna). MIT licensed.

<sub>UGC strategy · AI UGC · creative strategy · creative testing · hook research · creator outreach · influencer marketing · AI avatar video · lip sync · reel editing · Meta ads creative · TikTok ads · Claude skills · agent skills</sub>
