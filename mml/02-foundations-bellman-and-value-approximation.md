# Why does a long chain of steps hide which early move actually helped, and how do one-step checks and average comparisons cut that noise 235×?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** delay, noise, average, check, credit

## In 20 Seconds (Plain English · Zero Background · Zero Analogies)
When the final score arrives dozens of steps late, every early move gets mixed with earlier points and later luck. Ignoring past points, subtracting what that spot usually earns, and checking one step ahead keeps the exact right learning direction while cutting update noise 235.89×.

## Direct Plain-English Answer
When you only learn whether a run succeeded fifty steps later, every early move gets judged by the sum of fifty separate events—including steps before it and random luck after it. That giant swing drowns out which move truly helped, so learning crawls. Three simple changes fix the math: ignore points earned before the move, subtract what that starting spot usually earns, and check one step ahead against a running value estimate. In Lab 02, those three steps cut update noise 235.89 times without changing the right learning direction.

## Asking 'Why?' Five Times (Core Limit: Late feedback)
1. Why 1 — Why does basic score-based learning crawl on long tasks? Because each update jumps wildly up and down from one run to the next.
1. Why 2 — Why do the updates jump so violently? Because multiplying an early move by the entire run's score mixes in points earned earlier and unrelated randomness from dozens of later steps.
1. Why 3 — Why do dropping past points and subtracting the usual score cut noise 235.89×? Because the removed terms average to zero over time, so removing them keeps the exact right direction while collapsing spread.
1. Why 4 — Why can we not just run exact one-step checks on every state? Because exact tables require visiting every possible situation, which explodes far past what any computer can store in robotics or language.
1. Why 5 — What deep limit forces this trade-off? Late feedback: when outcomes arrive many steps after choices, you must always balance noisy full-run truth against imperfect short-step estimates.

## Deep Principle Directly (No Analogy)
Two exact rules govern credit over time. First, checking each spot's value against immediate points plus a down-weighted next-spot value shrinks the largest guess error by a fixed fraction every pass—down to 3.1 billionths after 30 passes when future steps carry weight 0.5. Second, subtracting any number that depends only on the current spot leaves the average learning direction mathematically unchanged while stripping out huge run-to-run swings (noise drops from 73.35 down to 0.311).

- **Exact condition that breaks it:** Because real problems have far too many situations to store in an exact lookup table, the usual-score estimator must be a learned math model. If that estimator guesses badly on unfamiliar situations, trusting its one-step check feeds wrong bias back into itself.
- **Why the fix works:** Ignoring past points removes zero-signal history, subtracting the spot's expected score centers every update around zero (only moves better than usual get pushed up), and blending short and long lookaheads trades a tiny bias for a 235.89× drop in noise.
- **Where it stops working:** Learned value checks break when the estimator extrapolates wildly onto unseen moves. Group-average baselines stall whenever all sampled attempts on a prompt tie with the exact same score (leaving zero difference to learn from).
- **How to disprove this:** If raw full-run scoring matched baseline-subtracted blended updates in noise on long tasks, or if down-weighted one-step checks failed to shrink error each round, this principle would be wrong.

## Verified CPU Lab Check
- **Measured result:** One-step checks cut worst value-guess error down to 3.1 billionths in 30 rounds; dropping past points, subtracting the usual average, and blending lookaheads cut update noise 235.89×.

## Four Deep Why-Questions (Check Your Understanding)
- **Q:** Why does dropping points earned before a move never hurt learning?
  - *Direct answer:* Because a move made at step 10 cannot change what already happened during steps 1 through 9; keeping those points only adds random noise.
  - *Common mistake:* Thinking every step in a winning run deserves credit for earlier points.
- **Q:** If every move in a run earns positive points, how does subtracting the average help?
  - *Direct answer:* Without subtracting the average, even weak moves look positive; subtracting it separates moves that beat expectations from moves that fell short.
  - *Common mistake:* Thinking positive scores should always push a choice upward.
- **Q:** Why does checking one step ahead shrink guess error reliably?
  - *Direct answer:* Because each pass replaces a guess with real immediate points plus a down-weighted next guess, cutting remaining guess error by at least that weight each round.
  - *Common mistake:* Thinking repeated self-checks can only rearrange guesses without getting closer to truth.
- **Q:** When does a group average replace a separate value estimator?
  - *Direct answer:* When running several attempts on the exact same starting prompt is cheap, the average score of that group acts as a clean baseline without training a second model.
  - *Common mistake:* Assuming every problem requires a huge separate value model.

## Paper Names & Verified Source
- **Bellman contraction** — *each one-step check shrinking the largest value error by at least the discount factor*
- **Reward-to-go and baseline** — *ignoring past points and grading a move only by how much it beat what that spot usually earns*
- **GAE (Generalized Advantage Estimation) & GRPO** — *blending quiet short-step guesses with noisy full-run scores, or using group averages without a value model*
- **Pinned Survey:** `research/deep-surveys/02-foundations-bellman-and-value-approximation.md` (SHA-256: `033c1ded5a0a184c…`)
- **Primary Sources:** `raw-material/auto-ingested/02.txt (pp. 55–75), 03.txt (pp. 2–40), ex1-ppo-README.md, rlvr-credit-assignment-and-verifier-gaming.md (arXiv:2605.05965), labs/lab02`
