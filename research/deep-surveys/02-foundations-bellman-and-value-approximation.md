# Why Late Scores Bury Early Moves — and How Comparing Against Normal Reveals the Signal

## Summary
When fifty steps stand between an early move and a final score, grading that move by the whole run drowns it in earlier points and later luck. Three surprisingly simple fixes—ignoring the past, subtracting what that starting spot usually earns, and checking one step ahead—collapse the noise dramatically while pointing in the exact same right direction.

## 1. Core Question & Direct Answer
**Why does waiting until the end of a long sequence hide which early move actually helped—and how do baseline comparisons and one-step checks uncover the truth?**

If you only learn whether a run succeeded fifty steps later, judging an early decision by the total run score lumps it together with points earned before the decision happened and dozens of random twists afterward. That giant swing makes updates bounce wildly from run to run, slowing learning to a crawl. Three simple mathematical moves clean up the signal: drop points earned before the choice, subtract what that starting spot usually earns, and anchor estimates by checking one step ahead. Crucially, removing past points and subtracting the usual baseline leaves the true learning direction mathematically untouched while stripping out massive run-to-run noise.

## 2. Underlying Mechanism
Two clean principles govern credit across time. First, checking each spot's value against immediate points plus a down-weighted estimate of the next spot forces the worst remaining guess error to shrink by a fixed fraction on every pass—converging reliably toward exact long-run values whenever future steps carry weight below one. Second, subtracting any baseline that depends only on where you started averages out to zero over time, so it never biases which move looks better, yet immediately centers every update around zero: moves that beat expectations get pushed up, and moves that fell short get pushed down.

**Exact condition that breaks it:** Real tasks have far too many situations to fit in an exact lookup table, so the "usual score" estimator must itself be a learned math model. Whenever that model guesses badly on unfamiliar territory, trusting its one-step check feeds biased errors right back into training.

## 3. Why It Is a Problem & Why It Is Hard
- **Why it is a problem:** Real environments contain more possible situations than any computer memory could ever tabulate, yet grading every decision by raw end-of-run totals is far too noisy for steady learning.
- **Why it is hard:** Every credit scheme must balance two opposing errors: full end-of-run totals are honest but wildly noisy, while learned one-step value guesses are calm and quiet but can drift into systematic error when trained on stale data.

## 4. Cause-and-Effect Chain
1. Why 1 — Why does basic outcome-based learning crawl on long multi-step tasks? Because update steps swing wildly up and down from one trial to the next.
1. Why 2 — Why do those updates bounce so violently? Because multiplying an early choice by the entire run's score mixes in points earned before the choice ever happened and unrelated randomness from dozens of later steps.
1. Why 3 — Why do dropping past points and subtracting the usual score quiet the noise without corrupting learning? Because the subtracted terms average to zero across runs, keeping the exact right direction while collapsing spread.
1. Why 4 — Why can we not simply solve exact one-step value checks for every situation? Because exact lookup tables require visiting and storing every possible state, which explodes impossibly in vision, language, or robotics.
1. Why 5 — What deep limit forces this trade-off? Late feedback: whenever outcomes arrive many steps after choices, every learner must balance noisy end-to-end truth against imperfect short-step estimates.

## 5. Why the Fix Works
Dropping past points strips out zero-cause history, subtracting what a starting spot usually earns turns every update into a clean "better or worse than expected?" comparison, and blending short lookaheads with longer outcomes trades a tiny controlled bias for a dramatic drop in update noise.

## 6. Research, Lab & Production Views (2026)
- **Universities:** Exact dynamic programming guarantees that repeated one-step checks shrink worst-case value error steadily whenever future steps are discounted, while recent theory reconnects blended advantage scores to selective credit methods that need no separate value model.
- **Frontier Labs:** Language and image labs increasingly drop the separate value estimator entirely to save half their chip memory, substituting the average score across a group of candidate attempts on the same prompt as a built-in baseline.
- **Live Systems:** Value models trained on historical logs routinely overestimate rare moves absent from those logs unless explicitly penalized downward or refreshed with fresh live trials.
- **Gap Between Papers and Real Use:** Dropping the separate value model saves huge memory and avoids bad value extrapolation, yet reintroduces delayed-feedback noise on long multi-step tasks—pushing teams toward group averages paired with targeted step credit.

## 7. Measured Lab Results
> Grading an early move by the entire run mixes in earlier points and later luck; dropping past points, subtracting what that spot usually earns, and checking one step ahead strip out noise without shifting the right learning direction.

| Measured Quantity | Value |
|---|---|
| Remaining value-guess error after repeated one-step checks | `3.1e-09` |
| Worst error shrink ratio per one-step check | `0.5` |
| Exact long-run value of the first option | `1.166667` |
| Exact long-run value of the second option | `2.166667` |
| Update noise under raw full-run scoring | `73.3506` |
| Update noise after dropping past points | `33.9753` |
| Update noise after subtracting the usual score | `1.5384` |
| Update noise after blending short and long lookaheads | `0.311` |
| Relative noise drop from raw scoring to blended baselines | `235.89` |

## 8. Related Concepts & Self-Check Questions
### Why Comparing Each Move Against the Usual Score Cuts Noise Without Bias
When a long sequence earns one outcome at the end, judging an early move by the entire run mixes in earlier points and later luck. Ignoring past points, subtracting what that starting spot usually earns, and checking one step ahead keeps the exact right learning direction while removing almost all of that random static.

- **Mechanism:** Three simple rules untangle delayed credit. First, points earned before a move could never have been caused by that move, so dropping them eliminates pure distraction. Second, subtracting the usual average score for that starting spot centers every update around zero without shifting which action is best: stronger-than-usual moves get reinforced, weaker-than-usual moves get suppressed. Third, updating each spot's value from immediate points plus a down-weighted next-spot value shrinks the largest remaining guess error reliably on every pass.
- **Worked numbers:** Stripping past points cuts update noise more than in half immediately, subtracting the starting spot's usual average cuts it by an order of magnitude further, and blending short lookaheads shrinks remaining noise by more than two orders of magnitude overall.
- **Common mistake:** Believing that subtracting a spot's usual score biases the learner or throws away useful information.
- **Where it stops working:** When the usual-score estimator is itself a learned neural network facing unfamiliar states, a bad estimate can inject bias even while making updates look smooth.

## 9. Limits, What Would Show This Is Wrong & Primary Sources
- **Core limit:** Late feedback (`feedback_or_delay`)
- **Where it stops:** Learned value checks break when the estimator extrapolates wildly onto unseen actions. Group-average baselines stall completely whenever every sampled attempt on a hard prompt ties with the exact same score, leaving zero contrast to learn from.
- **What would show this is wrong:** If grading moves by raw full-run totals learned just as steadily as baseline-subtracted blended updates on long tasks, or if discounted one-step checks failed to shrink value error each round, this principle would be wrong.
- **Lab script:** `labs/lab02_foundations_bellman_and_value_approximation.py`

**Research paper terminology:**
- **Bellman contraction** — *each one-step check shrinking the largest value error by at least the discount factor*
- **Reward-to-go and baseline** — *ignoring past points and grading a move only by how much it beat what that spot usually earns*
- **GAE (Generalized Advantage Estimation) & GRPO** — *blending quiet short-step guesses with noisy full-run scores, or using group averages without a value model*

**Primary sources:**
- **Primary Source 1:** `raw-material/auto-ingested/02.txt` (Lecture 02: *Foundations of Reinforcement Learning*, Shie Mannor, NVR TLV / ECE @ Technion, 2026; 77 pages)
  - **SHA-256:** `4feac8e1b9853df0af41ac8bd8c1f19e4a66f5360e2678b652e838e7ca8b9ce8`
  - **Inspection Scope:** `complete_source_read`
- **Primary Source 2:** `raw-material/auto-ingested/03.txt` (Lecture 03: *Scaling up: Deep Reinforcement Learning*, Ido Greenberg, 2026; 40 pages)
  - **SHA-256:** `758c227e8f1d0c374f7719095d7905bdb86de83e962525a70a88e17f1f81332d`
  - **Inspection Scope:** `complete_source_read`
