---
name: ugc-strategy-brief
description: Turns an audience problem, a real product result and whatever performance data exists into a UGC creative strategy a creator can actually shoot: one audience truth, a product-content fit, three distinct concept cards and the test each one runs. Use for UGC strategy, creative strategy, creator briefs, "what should our creators make", angles for paid social, or turning research into a brief.
when_to_use: ugc strategy, creative strategy, creator brief, ugc brief, angles, concepts for creators, paid social creative, what should we shoot, ai ugc
argument-hint: "[product] [audience] [platform] [results or research, if any]"
version: 0.2.0
---

# UGC strategy brief

Load `../marketing-ground-rules/SKILL.md` and `../brand-context/SKILL.md` first.

Cheap creative is only useful if it buys you a lesson or a usable ad. This skill decides
who you're talking to, why they'd keep watching, what the product proves on screen and what
the next test will teach.

## Phase 1: the audience truth

Write one moment, not a demographic. Pull it from real comments, reviews, support tickets,
sales calls or Reddit threads, and keep the exact quote apart from your read of it.

> For [audience in a situation], [felt tension] makes [outcome] matter; the product shows
> [observable change] on screen.

Cut starting points like "AI is changing everything". Nobody buys because of that sentence.

## Phase 2: product-content fit

Pick a result that reads at phone size: a finished task, a before/after, a score, a decision.
A feature list isn't a result. Then pick the vehicle that makes it interesting:

| Vehicle | Works when |
|---|---|
| Question → reveal | the product answers a question the setup raises |
| Effort flip | you can show the shortcut, with the saving actually measured |
| Relatable skit | the product changes the situation or lands the punchline |
| Mini tutorial | the task is the hook and the steps are few |
| Ladder / comparison | viewers can predict and argue |

**Deletion test:** take the product out. If the story still works, the integration is fake.
Rebuild it.

## Phase 3: three concept cards

Three genuinely different ideas, not one script with three faces. Each card:

1. Audience insight + where it came from
2. Angle and the belief it moves
3. First frame + first line (the watch reason)
4. Beats: setup → tension → real product payoff → next action
5. Proof asset and exactly what it proves ("proof asset needed" if it doesn't exist yet)
6. What the creator is free to change, and the non-negotiables (facts, claims, disclosure)
7. Hypothesis, primary metric and the decision the result triggers

Rank the cards by fit, evidence and how ready the proof is. Explain the order in a line each;
no made-up scores.

## Output

`./campaigns/ugc/<date>-brief.md` with the audience truth, the three cards and a dependency
list (assets, rights, landing page, tracking). Then hand the cards to `ugc-test-plan`.

## Never

- Borrow a real creator's face, voice, story or endorsement because the format worked.
- Present a synthetic presenter as a customer.
- Call anything a winner from views alone.

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "UGC strategy for our AI deck tool."

```markdown
Audience truth: founders don't hate decks, they hate the formatting at 2 a.m.
Product-content fit: the product is visual and fast, so screen proof beats talking about it.
Concept card 1: "2 a.m. formatting". Creator shows a real deadline, prompts the tool, the deck builds on screen. Test: hook rate vs control.
```

## What it won't do

- The audience truth comes from real evidence (reviews, threads, interviews), not a guess.
- AI or hired people demonstrate the product; they never pose as customers.
