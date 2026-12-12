---
name: ugc-test-plan
description: Designs creative tests that teach something: distinct concepts first, then hooks inside a winner, one primary metric, a control, a budget per cell and a decision rule, plus a learning log that keeps "attention signal" separate from "business signal". Use for creative testing plans, hook tests, UGC test budgets, reading test results, or "is this ad a winner".
when_to_use: creative test, hook test, ugc test plan, test budget, is this a winner, creative learning log, read my test results, ad testing
argument-hint: "[concepts or ads] [budget] [primary metric] [baseline CPA or hook rate]"
version: 0.2.0
---

# UGC test plan

Load `../marketing-ground-rules/SKILL.md` first.

Thirty avatar swaps of one weak script is one test, not thirty. This skill makes every
dollar of testing answer one question.

## Phase 1: the order

1. **Concept round:** 3 distinct audience/angle/format hypotheses, 2 hooks each.
2. **Hook round:** inside the best concept, change only the first 3 seconds.
3. **Body/CTA round:** hold the winning hook, change the middle or the ask.
4. **Validation:** run the final combination end to end, because parts interact.

## Phase 2: one metric that decides

Pick the business metric first (CPA, trial starts, purchases). Attention metrics (hook rate =
3-second views ÷ impressions, hold rate, CTR) diagnose; they don't crown winners.

## Phase 3: budget per cell

Run `python3 scripts/test_budget.py --cpa 40 --conversions 20 --cells 6` to get spend per
cell and total. If the budget can't buy ~20 conversions per cell, test on a cheaper proxy
event and say so, or test fewer cells.

## Phase 4: the decision rule, written before launch

> If cell B beats the control on [metric] by ≥ [X]% after [N] conversions each and [7] days,
> we [scale B / test B's hook in concept 2]. Otherwise we keep the control.

## Reading results

Diagnose before prescribing:
- Low attention → opening clarity, first-frame recognition, relevance.
- Attention, no clicks → product fit, proof, CTA.
- Clicks, no conversions → page continuity, load, offer, tracking.
- One creator fails a brief others nail → coach the creator. Most fail it → fix the brief.

Verdicts: **attention signal**, **business signal**, **replicated signal**, **inconclusive**,
**not tested**. "Winner" needs the named criterion met with comparable evidence.

## Output

`./campaigns/tests/<date>-plan.md` and a row per cell in `./campaigns/tests/learning-log.csv`
(date, concept, variable changed, metric, result, verdict, next test).

## Example

_Illustrative: it shows the shape of the output, not a real result._

**Ask:** "Test plan for 3 UGC concepts, ₹90k budget."

```markdown
Round 1: 3 concepts × 1 hook each, ₹30k each over 7 days. Metric that decides: cost per trial.
Control: current best ad. Decision rule (written now): a concept wins at 20%+ lower cost per trial
than control with 30+ trials; else no winner.
Learning log: hook rate is the attention signal; cost per trial is the business signal.
```

## What it won't do

- Small budgets can't read many cells; it cuts cells before it lowers the bar.
- A winner on attention alone isn't called a winner.
