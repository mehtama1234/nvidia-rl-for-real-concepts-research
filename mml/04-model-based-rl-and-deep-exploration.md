# Why does random guessing fail every time on an eight-step sequence, and why does rewarding surprise trap the learner at random noise?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** guess, chain, bonus, static, simulator

## In 20 Seconds (Plain English · Zero Background · Zero Analogies)
Needing eight right moves in a row makes random guessing fail exponentially (0/400 solves). Adding a visit bonus that shrinks with tries solves 315/400—whereas rewarding raw prediction error traps the learner for 2,648 steps on pure random static that can never be predicted.

## Direct Plain-English Answer
When a payoff only appears after eight exact right choices in a row, picking randomly at each step multiplies the odds down toward zero (0 solves out of 400 in Lab 04). Giving rarely tried paths a hopeful visit bonus that shrinks as you collect tries forces systematic search down untouched branches (315 solves out of 400). Warning: if instead you reward whatever the learner fails to predict, pure random noise (like flickering screen static) stays unpredictable forever and traps the learner (2,648 wasted steps, solves crash to 23).

## Asking 'Why?' Five Times (Core Limit: Unseen paths)
1. Why 1 — Why does occasional random guessing solve 0 out of 400 runs on an 8-step lock? Because needing eight consecutive right moves under random slips cuts the chance of reaching the end exponentially.
1. Why 2 — Why does a fading visit bonus solve 315 out of 400 runs? Because raising the score of untried branches makes the learner follow one whole untested path to its end instead of flipping coins halfway.
1. Why 3 — Why does adding a random flickering screen crash surprise-driven curiosity from 315 down to 23 solves (wasting 2,648 steps)? Because true random static can never be predicted, so surprise error never drops to zero.
1. Why 4 — Why does learning a simulator not remove all exploration error? Because planning many steps ahead inside an inaccurate simulator finds fake high-scoring shortcuts that fail in reality (1.0 drops to 0.4).
1. Why 5 — What deep limit binds both? Unseen paths: wherever you lack real data, both value estimates and learned simulators are guessing in the dark.

## Deep Principle Directly (No Analogy)
Two completely different kinds of unknowns exist. Missing-data uncertainty shrinks every time you visit a path—so adding a fading visit bonus guarantees you test every promising branch without getting stuck. Pure background randomness never shrinks no matter how many times you watch it—so rewarding raw prediction error creates an infinite false bonus. Likewise, planning ahead inside a learned simulator saves real tries only while the simulator is accurate; planning too far inside a slightly wrong simulator exploits its errors (return drops from 1.0 to 0.4 in Lab 04).

- **Exact condition that breaks it:** In large continuous or visual spaces, no exact state ever repeats, so visit counts must be estimated by matching a fixed unchanging target function—which still struggles if unrelated random clutter fills the input.
- **Why the fix works:** Visit-based bonuses and fixed-target prediction error shrink to zero once a path is known, separating untested paths from pure random noise; short-horizon planning inside accurate learned simulators saves expensive real-world tries.
- **Where it stops working:** Raw prediction-error curiosity breaks wherever unpredictable random noise exists in the observations; multi-step simulator planning breaks whenever simulator error grows faster than the lookahead depth.
- **How to disprove this:** If random coin-flip guessing solved long multi-step locks without exponential slowdown, or if raw surprise curiosity ignored pure random static, this principle would be wrong.

## Verified CPU Lab Check
- **Measured result:** Fading visit bonuses cut wasted tries from 157.9 down to 45.1 and solve 315/400 eight-step locks (versus 0/400 random); random screen static hijacks raw surprise for 2,648 steps (solves drop to 23).

## Four Deep Why-Questions (Check Your Understanding)
- **Q:** Why does a tiny 5% simulator error ruin a 20-step imagined plan?
  - *Direct answer:* Because step 2 starts from step 1's slightly wrong prediction, so errors stack up on every imagined step until the plan describes an imaginary world.
  - *Common mistake:* Thinking small single-step errors cancel out over long plans.
- **Q:** Why does strong search make simulator bias worse?
  - *Direct answer:* Search actively hunts for the highest predicted score, which reliably lands on whichever spots the simulator overestimated.
  - *Common mistake:* Thinking search will naturally avoid the simulator's blind spots.
- **Q:** When is building a learned simulator worth the extra effort?
  - *Direct answer:* When real-world trials are slow, expensive, or risky, and you can spare computer time to test plans before acting.
  - *Common mistake:* Building a slow simulator when real simulation is already fast and cheap.
- **Q:** How do real systems keep simulator speed from slowing down live decisions?
  - *Direct answer:* They use the slow planner during training, then copy its best choices into a fast direct controller for live use.
  - *Common mistake:* Running deep tree search directly inside a millisecond control loop.

## Paper Names & Verified Source
- **Optimism under uncertainty / UCB** — *adding a temporary bonus to rarely tried choices that fades as you collect tries*
- **Noisy TV problem & RND** — *getting trapped by pure random static versus using a fixed unchanging target to measure visits*
- **Model bias & EfficientZero V2 / DORA** — *planning errors from exploiting mistakes inside a learned simulator, and modern tree-search world models*
- **Pinned Survey:** `research/deep-surveys/04-model-based-rl-and-deep-exploration.md` (SHA-256: `6538c86972b4311b…`)
- **Primary Sources:** `raw-material/auto-ingested/06.txt (pp. 1–15), 07-08.txt (pp. 1–51), efficientzero-v2-and-model-based-rl.md (arXiv:2402.11317, arXiv:2403.00564), labs/lab04`
