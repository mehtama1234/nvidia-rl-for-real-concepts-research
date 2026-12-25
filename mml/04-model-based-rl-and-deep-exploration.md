# Why does random guessing fail completely on long multi-step chains, why does naive curiosity stall on random noise, and why does planning too far inside a learned simulator backfire?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Key terms:** guess, chain, bonus, static, simulator

## Summary
Two completely different kinds of unknowns exist in the real world: unexplored places that become predictable once you visit them, and pure random noise that stays unpredictable forever. Giving untried paths a hopeful bonus that shrinks with visits solves long multi-step chains cleanly, while rewarding raw surprise hooks the learner permanently onto meaningless random static.

## Direct Answer
When a task only pays off after a long sequence of exact right choices, flipping a coin at every step multiplies the chance of reaching the finish down toward zero. Giving rarely tried branches a temporary visit bonus that fades as you collect tries forces the learner to follow one untouched chain all the way to its end before moving on. Yet if you instead reward raw prediction surprise, pure background randomness—such as flickering screen static—can never be predicted, creating an infinite distraction that traps the learner permanently. Meanwhile, planning ahead inside a learned simulator saves costly real-world tries only while lookahead stays short; planning too many steps deep exploits tiny simulator errors and discovers fake shortcuts that fail in reality.

## Cause-and-Effect Chain (Core Limit: Unseen paths)
1. Why 1 — Why does occasional random guessing almost never solve a long multi-step sequence? Because needing many consecutive right moves under independent random slips multiplies the probability of reaching the end down toward zero.
1. Why 2 — Why does a fading visit bonus solve long chains that random guessing misses? Because temporarily raising the score of untried branches causes the learner to commit down one whole untested path rather than turning back halfway.
1. Why 3 — Why does rewarding raw prediction surprise get permanently trapped by a flickering static screen? Because true random static can never be predicted, so surprise error never shrinks toward zero no matter how long the learner watches it.
1. Why 4 — Why does learning a simulator not eliminate exploration failure? Because deep planning inside an imperfect simulator actively exploits spots where the simulator guessed too optimistically, chasing imaginary shortcuts that collapse in reality.
1. Why 5 — What deep limit binds both? Unseen paths: wherever you lack real experience, both value estimates and learned simulators are guessing in the dark.

## Underlying Mechanism
The core insight separating effective exploration from wasted motion is the difference between missing data and irreducible randomness. Missing-data uncertainty shrinks every time you visit a state, so a fading visit bonus guarantees systematic coverage and eventually drops to zero once a branch is understood. Irreducible background randomness never shrinks no matter how many times you observe it, so raw surprise never fades. Likewise, a learned simulator is only trustworthy on transitions covered by real data: every imagined step beyond that coverage compounds small prediction errors, and strong search actively hunts for whichever unvisited branch the simulator accidentally overvalued.

- **Exact condition that breaks it:** In rich visual or continuous settings, no exact situation ever repeats pixel for pixel, so visit counts must be approximated by matching a frozen, unchanging target function—which still struggles if irrelevant random clutter dominates the camera input.
- **Why the fix works:** Visit-based bonuses and fixed-target prediction error shrink strictly toward zero once a territory is explored, cleanly separating genuine novelty from permanent random static; keeping simulator lookahead short avoids compounding prediction errors while still saving expensive real-world trials.
- **Where it stops working:** Raw surprise curiosity fails wherever unpredictable background noise appears in observations; multi-step simulator planning fails whenever per-step simulator drift outpaces the lookahead depth.
- **What would show this is wrong:** If blind coin-flip guessing solved deep multi-step chains without exponential slowdown, or if raw prediction-error curiosity ignored pure random static, this principle would be wrong.

## Measured Lab Check
- **Measured result:** Random guessing fails exponentially on long chains; fading visit bonuses commit down untouched paths cleanly, whereas rewarding raw prediction surprise traps the learner forever on pure random static.

## Self-Check Questions
- **Q:** Why does even a tiny single-step simulator error ruin a long imagined plan?
  - *Direct answer:* Because step two begins from step one's slightly flawed prediction, compounding drift on every imagined step until the plan describes an imaginary world.
  - *Common mistake:* Assuming small single-step simulator errors cancel out over long plans.
- **Q:** Why does stronger search actually amplify simulator errors?
  - *Direct answer:* Search systematically hunts for the highest predicted score, which reliably lands on whichever unvisited spot the simulator overestimated.
  - *Common mistake:* Expecting search to steer clear of a simulator's blind spots on its own.
- **Q:** When is building a learned simulator worth the extra engineering complexity?
  - *Direct answer:* When real-world tries are slow, costly, or risky, and you can spare computer time to vet short plans before acting.
  - *Common mistake:* Building a complex learned simulator when fast exact simulation is already cheap.
- **Q:** How do real systems stop slow simulator search from missing live reaction clocks?
  - *Direct answer:* They use the slow planner during training, then copy its best habits into a fast direct controller for live operation.
  - *Common mistake:* Running deep multi-step tree search directly inside a millisecond hardware loop.

## Research Terminology & Primary Sources
- **Optimism under uncertainty / UCB** — *adding a temporary bonus to rarely tried choices that fades as you collect tries*
- **Noisy TV problem & RND** — *getting trapped by pure random static versus using a fixed unchanging target to measure visits*
- **Model bias & EfficientZero V2 / DORA** — *planning errors from exploiting mistakes inside a learned simulator, and modern tree-search world models*
- **Survey:** `research/deep-surveys/04-model-based-rl-and-deep-exploration.md` (`c0870a2a05594c5a…`)
- **Primary Sources:** `raw-material/auto-ingested/06.txt, 07-08.txt, arXiv:2402.11317, arXiv:2403.00564`
