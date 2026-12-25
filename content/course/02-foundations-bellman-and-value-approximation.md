---json
{
  "num": 2,
  "key": "p2",
  "slug": "02-foundations-bellman-and-value-approximation",
  "short_title": "One-Step Checks & Cutting Noise 235×",
  "lectures": "Lectures 02 & 03 · Exercise 1",
  "glyph": "contract",
  "glyph2": "baseline",
  "limit": "feedback_or_delay",
  "limit_label": "Late feedback",
  "lab_id": "lab02_foundations_bellman_and_value_approximation",
  "everyday_words": ["delay", "noise", "average", "check", "credit"],
  "sources": "raw-material/auto-ingested/02.txt (pp. 55–75), 03.txt (pp. 2–40), ex1-ppo-README.md, rlvr-credit-assignment-and-verifier-gaming.md (arXiv:2605.05965), labs/lab02",
  "lab_takeaway": "One-step checks cut worst value-guess error down to 3.1 billionths in 30 rounds; dropping past points, subtracting the usual average, and blending lookaheads cut update noise 235.89×."
}
---

# Why Late Scores Bury Early Moves — and How Baseline Comparisons Cut Noise 235×

> When the final score arrives dozens of steps late, every early move gets mixed with earlier points and later luck. Ignoring past points, subtracting what that spot usually earns, and checking one step ahead keeps the exact right learning direction while cutting update noise 235.89×.

## Core Question & Direct Answer

**Why does a long chain of steps hide which early move actually helped, and how do one-step checks and average comparisons cut that noise 235×?**

When you only learn whether a run succeeded fifty steps later, every early move gets judged by the sum of fifty separate events—including steps before it and random luck after it. That giant swing drowns out which move truly helped, so learning crawls. Three simple changes fix the math: ignore points earned before the move, subtract what that starting spot usually earns, and check one step ahead against a running value estimate. In Lab 02, those three steps cut update noise 235.89 times without changing the right learning direction.

## Underlying Mechanism

Two exact rules govern credit over time. First, checking each spot's value against immediate points plus a down-weighted next-spot value shrinks the largest guess error by a fixed fraction every pass—down to 3.1 billionths after 30 passes when future steps carry weight 0.5. Second, subtracting any number that depends only on the current spot leaves the average learning direction mathematically unchanged while stripping out huge run-to-run swings (noise drops from 73.35 down to 0.311).

**Exact condition that breaks it:** Because real problems have far too many situations to store in an exact lookup table, the usual-score estimator must be a learned math model. If that estimator guesses badly on unfamiliar situations, trusting its one-step check feeds wrong bias back into itself.

## Why It Is a Problem & Why It Is Hard

- **Why it is a problem:** Real tasks have more possible situations than atoms in the universe, so exact value tables cannot fit in computer memory—yet grading every move by the raw final score of a long run is far too noisy to learn quickly.
- **Why it is hard:** Every credit method sits on a hard balance: full end-to-end scores are unbiased but wildly noisy, while learned short-step value guesses are quiet but can drift into wrong answers when trained on stale records.

## Five-Why Chain

1. Why 1 — Why does basic score-based learning crawl on long tasks? Because each update jumps wildly up and down from one run to the next.
2. Why 2 — Why do the updates jump so violently? Because multiplying an early move by the entire run's score mixes in points earned earlier and unrelated randomness from dozens of later steps.
3. Why 3 — Why do dropping past points and subtracting the usual score cut noise 235.89×? Because the removed terms average to zero over time, so removing them keeps the exact right direction while collapsing spread.
4. Why 4 — Why can we not just run exact one-step checks on every state? Because exact tables require visiting every possible situation, which explodes far past what any computer can store in robotics or language.
5. Why 5 — What deep limit forces this trade-off? Late feedback: when outcomes arrive many steps after choices, you must always balance noisy full-run truth against imperfect short-step estimates.

## Why the Fix Works

Ignoring past points removes zero-signal history, subtracting the spot's expected score centers every update around zero (only moves better than usual get pushed up), and blending short and long lookaheads trades a tiny bias for a 235.89× drop in noise.

## Three Views (Universities, Frontier Labs, Live Systems)

- **Universities:** Exact dynamic programming shows one-step checks shrink worst-case guess error by a fixed fraction every round whenever future steps carry weight below 1. Recent 2026 research reconnects blended advantage scores back to selective credit traces that work even without a separate value network.
- **Frontier Labs:** Large language-model and image-model labs often drop the separate value estimator completely to save half their chip memory, replacing it with the average score of a group of attempts on the same prompt.
- **Live Systems:** Value estimators trained on old logged records routinely overrate moves that rarely appeared in the logs unless penalized downward or refreshed with fresh live runs.
- **Gap Diagnosis:** Removing the separate value estimator saves memory and avoids bad value guesses, yet brings back high delayed-feedback noise on long multi-step tasks—pushing teams toward group averages and targeted step credit.

## Where It Stops & Disproof Check

- **Where it stops:** Learned value checks break when the estimator extrapolates wildly onto unseen moves. Group-average baselines stall whenever all sampled attempts on a prompt tie with the exact same score (leaving zero difference to learn from).
- **Disproof check:** If raw full-run scoring matched baseline-subtracted blended updates in noise on long tasks, or if down-weighted one-step checks failed to shrink error each round, this principle would be wrong.

## Related Deep-Dive Concepts

### Why Comparing Each Move Against the Usual Score Cuts Noise Over 200 Times [bellman-and-variance | u2 | 2]

- **Limit:** Late feedback
- **Plain answer:** When a long sequence of decisions earns one final score at the end, judging an early move by the whole run mixes in earlier points and dozens of later random events. Dropping past points, subtracting what that starting spot usually earns, and checking one step ahead keeps the exact right learning direction while cutting random update noise more than 200 times.
- **Mechanism:** Three exact facts simplify delayed credit. First, points earned before a decision cannot have been caused by that decision, so dropping them removes pure noise. Second, subtracting the average score usually earned from the current spot centers updates around zero: better-than-usual moves get pushed up and worse-than-usual moves get pushed down without biasing the average. Third, updating each spot's value by checking immediate points plus a fraction of the next spot's value shrinks the largest guess error by that same fraction every pass.
- **What changed:** Stopped grading moves by raw full-run totals; graded each move by how much future score beat that spot's usual average.
- **Why it helps:** Stripping past points and subtracting the usual baseline removes huge random swings while preserving the exact right direction.
- **Why it matters:** Whenever results arrive many steps late, raw scores drown out signal unless centered against a baseline.
- **Common mistake:** Thinking subtracting the usual score biases the learner or throws away real information.
- **Worked numbers:** In Lab 02, update noise drops from 73.35 (full run) to 33.99 (future only) to 1.54 (minus usual average) to 0.311 (blended lookahead), a 235.89× reduction.
- **Where it stops:** When the estimated average for a spot is itself learned by a math model on unfamiliar situations, a wrong estimate can introduce error even while quieting noise.

#### Steps

1. Start with raw end-of-run scoring: every move gets multiplied by the entire run's score (noise = 73.35 in Lab 02).
2. Drop points earned before the move happened: noise immediately falls more than half (to 33.99).
3. Subtract what that starting spot usually earns: now only moves better than usual get positive credit (noise drops to 1.54).
4. Blend short one-step lookaheads with longer runs: noise drops to 0.311—a 235.89× total reduction.
5. Repeat one-step value checks across spots so the largest guess error shrinks to 3.1 billionths after 30 passes.

#### Deep Why-Questions

- **Q:** Why does dropping points earned before a move never hurt learning?
  - **Direct:** Because a move made at step 10 cannot change what already happened during steps 1 through 9; keeping those points only adds random noise.
  - **Mistake:** Thinking every step in a winning run deserves credit for earlier points.
- **Q:** If every move in a run earns positive points, how does subtracting the average help?
  - **Direct:** Without subtracting the average, even weak moves look positive; subtracting it separates moves that beat expectations from moves that fell short.
  - **Mistake:** Thinking positive scores should always push a choice upward.
- **Q:** Why does checking one step ahead shrink guess error reliably?
  - **Direct:** Because each pass replaces a guess with real immediate points plus a down-weighted next guess, cutting remaining guess error by at least that weight each round.
  - **Mistake:** Thinking repeated self-checks can only rearrange guesses without getting closer to truth.
- **Q:** When does a group average replace a separate value estimator?
  - **Direct:** When running several attempts on the exact same starting prompt is cheap, the average score of that group acts as a clean baseline without training a second model.
  - **Mistake:** Assuming every problem requires a huge separate value model.

## Technical Terms Reference

| Research Paper Name | Plain Meaning |
|---|---|
| `Bellman contraction` | each one-step check shrinking the largest value error by at least the discount factor |
| `Reward-to-go and baseline` | ignoring past points and grading a move only by how much it beat what that spot usually earns |
| `GAE (Generalized Advantage Estimation) & GRPO` | blending quiet short-step guesses with noisy full-run scores, or using group averages without a value model |
