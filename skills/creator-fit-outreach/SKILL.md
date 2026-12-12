---
name: creator-fit-outreach
description: Builds a creator-fit scorecard, researches one real creator at a time, and drafts a personal pitch with a clear reply path, so outreach reads like a person who watched their videos. Use for creator outreach, influencer outreach, finding the right creators, personalised pitches, creator shortlists or a creator campaign process.
when_to_use: creator outreach, influencer outreach, ugc creators, find creators, creator shortlist, pitch a creator, creator dm, creator email, creator campaign
argument-hint: "[product] [audience] [platform] [creator handles, if any]"
version: 0.2.0
---

# Creator fit outreach

Load `../marketing-ground-rules/SKILL.md` first.

Follower count is the last thing to look at. Fit is whether this person's audience has the
problem and whether they can show the product honestly in their own voice.

## Phase 1: the fit scorecard

Write gates (pass/fail) and signals (weighted) before looking at anyone:

- **Gates:** audience matches the buyer, posts in the last 30 days, no conflicting sponsor
  in the last 60, content would survive the deletion test with your product in it.
- **Signals:** comment quality (questions, not emojis), format skill (hooks, pacing, demos),
  repeat performance (median views of last 12, not the best one), truthful delivery,
  reliability (do they post when they say).

## Phase 2: research one creator properly

For each creator note 3 specific videos with links and what each did well, their usual
format, the audience's recurring questions, and one idea only they could make with the
product. If you can't name a specific video, you haven't researched them.

## Phase 3: the pitch

- Line 1: a specific video and what you noticed in it.
- Line 2: why their audience has the problem, in their audience's words.
- Line 3: the concept idea, offered as a starting point they can rewrite.
- Line 4: the offer (paid, product, rev share) said plainly, and one easy next step.

Under 90 words. No "I hope this finds you well". No fake familiarity.

## Phase 4: the reply path

Map what happens on yes, maybe, rate card and no, with owner and response time for each.
A yes gets a brief from `ugc-strategy-brief` within 24 hours.

## Output

`./campaigns/creators/<date>-shortlist.csv` (handle, gates, signal scores, 3 videos, idea,
status) and one pitch draft per creator. A person sends them.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Shortlist and pitch 5 creators for our AI video tool."

```markdown
Scorecard: audience match 3/3 · makes tool demos 2/3 · comment quality 3/3 · posting rhythm 2/2 · brand safety pass
Pitch to @sample.creator: "Your reel on cutting a 40-min podcast into shorts (8 Nov) is the exact job our tool does.
Would you try it on your next one? If it saves you an hour, we'd pay for a post. If not, no post."
Reply path: yes → brief + rate ask · maybe → 1 follow-up in 5 days · no reply → stop.
```

## What it won't do

- One creator at a time, researched properly; it doesn't mass-mail.
- Rates and contracts are the person's call; paid posts are always disclosed.
