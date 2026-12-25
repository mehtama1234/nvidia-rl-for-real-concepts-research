---json
{
  "num": 2,
  "key": "p2",
  "slug": "02-foundations-bellman-and-value-approximation",
  "short_title": "Why Late Scores Bury Early Moves — and How Baselines Reveal Signal",
  "lectures": "Delayed Credit & Noise Reduction",
  "glyph": "contract",
  "glyph2": "baseline",
  "limit": "feedback_or_delay",
  "limit_label": "Late feedback",
  "lab_id": "lab02_foundations_bellman_and_value_approximation",
  "everyday_words": ["delay", "noise", "average", "check", "credit"],
  "sources": "raw-material/auto-ingested/02.txt, 03.txt, ex1-ppo-README.md, arXiv:2605.05965",
  "lab_takeaway": "Grading an early move by the entire run mixes in earlier points and later luck; dropping past points, subtracting what that spot usually earns, and checking one step ahead strip out noise without shifting the right learning direction."
}
---

# Why Late Scores Bury Early Moves — and How Comparing Against Normal Reveals the Signal

> When fifty steps stand between an early move and a final score, grading that move by the whole run drowns it in earlier points and later luck. Three surprisingly simple fixes—ignoring the past, subtracting what that starting spot usually earns, and checking one step ahead—collapse the noise dramatically while pointing in the exact same right direction.

## Core Question & Direct Answer

**Why does waiting until the end of a long sequence hide which early move actually helped—and how do baseline comparisons and one-step checks uncover the truth?**

If you only learn whether a run succeeded fifty steps later, judging an early decision by the total run score lumps it together with points earned before the decision happened and dozens of random twists afterward. That giant swing makes updates bounce wildly from run to run, slowing learning to a crawl. Three simple mathematical moves clean up the signal: drop points earned before the choice, subtract what that starting spot usually earns, and anchor estimates by checking one step ahead. Crucially, removing past points and subtracting the usual baseline leaves the true learning direction mathematically untouched while stripping out massive run-to-run noise.

## Underlying Mechanism

Two clean principles govern credit across time. First, checking each spot's value against immediate points plus a down-weighted estimate of the next spot forces the worst remaining guess error to shrink by a fixed fraction on every pass—converging reliably toward exact long-run values whenever future steps carry weight below one. Second, subtracting any baseline that depends only on where you started averages out to zero over time, so it never biases which move looks better, yet immediately centers every update around zero: moves that beat expectations get pushed up, and moves that fell short get pushed down.

**Exact condition that breaks it:** Real tasks have far too many situations to fit in an exact lookup table, so the "usual score" estimator must itself be a learned math model. Whenever that model guesses badly on unfamiliar territory, trusting its one-step check feeds biased errors right back into training.

## Why It Is a Problem & Why It Is Hard

- **Why it is a problem:** Real environments contain more possible situations than any computer memory could ever tabulate, yet grading every decision by raw end-of-run totals is far too noisy for steady learning.
- **Why it is hard:** Every credit scheme must balance two opposing errors: full end-of-run totals are honest but wildly noisy, while learned one-step value guesses are calm and quiet but can drift into systematic error when trained on stale data.

## Five-Why Chain

1. Why 1 — Why does basic outcome-based learning crawl on long multi-step tasks? Because update steps swing wildly up and down from one trial to the next.
2. Why 2 — Why do those updates bounce so violently? Because multiplying an early choice by the entire run's score mixes in points earned before the choice ever happened and unrelated randomness from dozens of later steps.
3. Why 3 — Why do dropping past points and subtracting the usual score quiet the noise without corrupting learning? Because the subtracted terms average to zero across runs, keeping the exact right direction while collapsing spread.
4. Why 4 — Why can we not simply solve exact one-step value checks for every situation? Because exact lookup tables require visiting and storing every possible state, which explodes impossibly in vision, language, or robotics.
5. Why 5 — What deep limit forces this trade-off? Late feedback: whenever outcomes arrive many steps after choices, every learner must balance noisy end-to-end truth against imperfect short-step estimates.

## Why the Fix Works

Dropping past points strips out zero-cause history, subtracting what a starting spot usually earns turns every update into a clean "better or worse than expected?" comparison, and blending short lookaheads with longer outcomes trades a tiny controlled bias for a dramatic drop in update noise.

## Three Views (Universities, Frontier Labs, Live Systems)

- **Universities:** Exact dynamic programming guarantees that repeated one-step checks shrink worst-case value error steadily whenever future steps are discounted, while recent theory reconnects blended advantage scores to selective credit methods that need no separate value model.
- **Frontier Labs:** Language and image labs increasingly drop the separate value estimator entirely to save half their chip memory, substituting the average score across a group of candidate attempts on the same prompt as a built-in baseline.
- **Live Systems:** Value models trained on historical logs routinely overestimate rare moves absent from those logs unless explicitly penalized downward or refreshed with fresh live trials.
- **Gap Diagnosis:** Dropping the separate value model saves huge memory and avoids bad value extrapolation, yet reintroduces delayed-feedback noise on long multi-step tasks—pushing teams toward group averages paired with targeted step credit.

## Where It Stops & What Would Show This Is Wrong

- **Where it stops:** Learned value checks break when the estimator extrapolates wildly onto unseen actions. Group-average baselines stall completely whenever every sampled attempt on a hard prompt ties with the exact same score, leaving zero contrast to learn from.
- **What would show this is wrong:** If grading moves by raw full-run totals learned just as steadily as baseline-subtracted blended updates on long tasks, or if discounted one-step checks failed to shrink value error each round, this principle would be wrong.

## Related Deep-Dive Concepts

### Why Comparing Each Move Against the Usual Score Cuts Noise Without Bias [bellman-and-variance | u2 | 2]

- **Limit:** Late feedback
- **Plain answer:** When a long sequence earns one outcome at the end, judging an early move by the entire run mixes in earlier points and later luck. Ignoring past points, subtracting what that starting spot usually earns, and checking one step ahead keeps the exact right learning direction while removing almost all of that random static.
- **Mechanism:** Three simple rules untangle delayed credit. First, points earned before a move could never have been caused by that move, so dropping them eliminates pure distraction. Second, subtracting the usual average score for that starting spot centers every update around zero without shifting which action is best: stronger-than-usual moves get reinforced, weaker-than-usual moves get suppressed. Third, updating each spot's value from immediate points plus a down-weighted next-spot value shrinks the largest remaining guess error reliably on every pass.
- **What changed:** Stopped grading decisions by raw full-run totals; graded each choice by how much future outcome beat that spot's normal expectation.
- **Why it helps:** Stripping past points and subtracting the usual baseline removes huge random swings while preserving the exact right direction.
- **Why it matters:** Whenever feedback arrives many steps late, raw scores drown out true cause and effect unless centered against a baseline.
- **Common mistake:** Believing that subtracting a spot's usual score biases the learner or throws away useful information.
- **Worked numbers:** Stripping past points cuts update noise more than in half immediately, subtracting the starting spot's usual average cuts it by an order of magnitude further, and blending short lookaheads shrinks remaining noise by more than two orders of magnitude overall.
- **Where it stops:** When the usual-score estimator is itself a learned neural network facing unfamiliar states, a bad estimate can inject bias even while making updates look smooth.

#### Steps

1. Start with raw end-of-run scoring where every move gets judged by the entire run's total.
2. Drop points earned before the move occurred so unrelated past luck disappears immediately.
3. Subtract what that starting spot usually earns so only moves beating expectations earn positive credit.
4. Blend calm one-step lookaheads with longer run outcomes to collapse remaining random swings.
5. Repeat one-step value checks across states so guess error shrinks steadily round after round.

#### Deep Why-Questions

- **Q:** Why does throwing away points earned before a move never hurt learning?
  - **Direct:** Because a decision made halfway through a run cannot alter what already happened earlier; keeping earlier points only adds random noise.
  - **Mistake:** Thinking every step inside a winning run deserves credit for points earned before it happened.
- **Q:** If every move in a run earns positive points, why does subtracting the average help?
  - **Direct:** Without subtracting the average, even mediocre moves look positive and get pushed up; subtracting it cleanly separates better-than-usual moves from weaker ones.
  - **Mistake:** Thinking any positive score should automatically reinforce a choice.
- **Q:** Why does checking one step ahead shrink value guess error reliably?
  - **Direct:** Because each pass anchors the estimate to real immediate points plus a down-weighted next guess, guaranteeing the worst remaining error shrinks every round.
  - **Mistake:** Thinking updating guesses against other guesses just shuffles errors in a circle.
- **Q:** When can a group average replace a separate value estimator?
  - **Direct:** Whenever generating several independent tries on the exact same starting prompt is cheap, the group's average score provides an instant baseline without training a second model.
  - **Mistake:** Assuming every problem requires maintaining a huge separate value network.

## Technical Terms Reference

| Research Paper Name | Plain Meaning |
|---|---|
| `Bellman contraction` | each one-step check shrinking the largest value error by at least the discount factor |
| `Reward-to-go and baseline` | ignoring past points and grading a move only by how much it beat what that spot usually earns |
| `GAE (Generalized Advantage Estimation) & GRPO` | blending quiet short-step guesses with noisy full-run scores, or using group averages without a value model |
