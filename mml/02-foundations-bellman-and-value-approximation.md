# Why does waiting until the end of a long sequence hide which early move actually helped—and how do baseline comparisons and one-step checks uncover the truth?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Key terms:** delay, noise, average, check, credit

## Summary
When fifty steps stand between an early move and a final score, grading that move by the whole run drowns it in earlier points and later luck. Three surprisingly simple fixes—ignoring the past, subtracting what that starting spot usually earns, and checking one step ahead—collapse the noise dramatically while pointing in the exact same right direction.

## Direct Answer
If you only learn whether a run succeeded fifty steps later, judging an early decision by the total run score lumps it together with points earned before the decision happened and dozens of random twists afterward. That giant swing makes updates bounce wildly from run to run, slowing learning to a crawl. Three simple mathematical moves clean up the signal: drop points earned before the choice, subtract what that starting spot usually earns, and anchor estimates by checking one step ahead. Crucially, removing past points and subtracting the usual baseline leaves the true learning direction mathematically untouched while stripping out massive run-to-run noise.

## Cause-and-Effect Chain (Core Limit: Late feedback)
1. Why 1 — Why does basic outcome-based learning crawl on long multi-step tasks? Because update steps swing wildly up and down from one trial to the next.
1. Why 2 — Why do those updates bounce so violently? Because multiplying an early choice by the entire run's score mixes in points earned before the choice ever happened and unrelated randomness from dozens of later steps.
1. Why 3 — Why do dropping past points and subtracting the usual score quiet the noise without corrupting learning? Because the subtracted terms average to zero across runs, keeping the exact right direction while collapsing spread.
1. Why 4 — Why can we not simply solve exact one-step value checks for every situation? Because exact lookup tables require visiting and storing every possible state, which explodes impossibly in vision, language, or robotics.
1. Why 5 — What deep limit forces this trade-off? Late feedback: whenever outcomes arrive many steps after choices, every learner must balance noisy end-to-end truth against imperfect short-step estimates.

## Underlying Mechanism
Two clean principles govern credit across time. First, checking each spot's value against immediate points plus a down-weighted estimate of the next spot forces the worst remaining guess error to shrink by a fixed fraction on every pass—converging reliably toward exact long-run values whenever future steps carry weight below one. Second, subtracting any baseline that depends only on where you started averages out to zero over time, so it never biases which move looks better, yet immediately centers every update around zero: moves that beat expectations get pushed up, and moves that fell short get pushed down.

- **Exact condition that breaks it:** Real tasks have far too many situations to fit in an exact lookup table, so the "usual score" estimator must itself be a learned math model. Whenever that model guesses badly on unfamiliar territory, trusting its one-step check feeds biased errors right back into training.
- **Why the fix works:** Dropping past points strips out zero-cause history, subtracting what a starting spot usually earns turns every update into a clean "better or worse than expected?" comparison, and blending short lookaheads with longer outcomes trades a tiny controlled bias for a dramatic drop in update noise.
- **Where it stops working:** Learned value checks break when the estimator extrapolates wildly onto unseen actions. Group-average baselines stall completely whenever every sampled attempt on a hard prompt ties with the exact same score, leaving zero contrast to learn from.
- **What would show this is wrong:** If grading moves by raw full-run totals learned just as steadily as baseline-subtracted blended updates on long tasks, or if discounted one-step checks failed to shrink value error each round, this principle would be wrong.

## Measured Lab Check
- **Measured result:** Grading an early move by the entire run mixes in earlier points and later luck; dropping past points, subtracting what that spot usually earns, and checking one step ahead strip out noise without shifting the right learning direction.

## Self-Check Questions
- **Q:** Why does throwing away points earned before a move never hurt learning?
  - *Direct answer:* Because a decision made halfway through a run cannot alter what already happened earlier; keeping earlier points only adds random noise.
  - *Common mistake:* Thinking every step inside a winning run deserves credit for points earned before it happened.
- **Q:** If every move in a run earns positive points, why does subtracting the average help?
  - *Direct answer:* Without subtracting the average, even mediocre moves look positive and get pushed up; subtracting it cleanly separates better-than-usual moves from weaker ones.
  - *Common mistake:* Thinking any positive score should automatically reinforce a choice.
- **Q:** Why does checking one step ahead shrink value guess error reliably?
  - *Direct answer:* Because each pass anchors the estimate to real immediate points plus a down-weighted next guess, guaranteeing the worst remaining error shrinks every round.
  - *Common mistake:* Thinking updating guesses against other guesses just shuffles errors in a circle.
- **Q:** When can a group average replace a separate value estimator?
  - *Direct answer:* Whenever generating several independent tries on the exact same starting prompt is cheap, the group's average score provides an instant baseline without training a second model.
  - *Common mistake:* Assuming every problem requires maintaining a huge separate value network.

## Research Terminology & Primary Sources
- **Bellman contraction** — *each one-step check shrinking the largest value error by at least the discount factor*
- **Reward-to-go and baseline** — *ignoring past points and grading a move only by how much it beat what that spot usually earns*
- **GAE (Generalized Advantage Estimation) & GRPO** — *blending quiet short-step guesses with noisy full-run scores, or using group averages without a value model*
- **Survey:** `research/deep-surveys/02-foundations-bellman-and-value-approximation.md` (`c253cfc73b249f51…`)
- **Primary Sources:** `raw-material/auto-ingested/02.txt, 03.txt, ex1-ppo-README.md, arXiv:2605.05965`
