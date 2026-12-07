# Why does copying good examples fail when your own choices change what happens next?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** copy, mistake, score, shortcut, recover

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does copying expert moves break down when small mistakes lead into new situations, and what breaks when you switch to chasing a score?

When you only copy expert moves, one small mistake pushes you into a spot the experts never showed you, so you cannot recover. Switching to a score lets you practice recovery and invent stronger moves, yet a sloppy score invites a cheap shortcut that beats the score while ruining the real goal. The answer changes when clear right answers already exist or your choice does not change the next situation, because plain copying works cleanly there.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Shifted from supervised imitation of fixed expert labels to reward-driven interactive learning, paired with seven problem-formulation axes (data source, training bottleneck, inference bottleneck, exploration, reward design, generalization scope, and multi-agent coupling) from Lectures 01 and 05.
2. **Why it helps:** Scoring outcomes across interactive rollouts exposes the learner to off-demonstration states and lets it practice recovery actions, while matching the algorithm to the true data, compute, and reward structure prevents wasting budget on mismatched loops.
3. **Why that matters:** Directly confronts the incentive and proxy gap: a dense proxy score triggers reward hacking (gaming the metric instead of solving the task), whereas a sparse true score stalls learning in local optima or zero-signal regions.
4. **Simple picture:** A tightrope walker who only watched videos of perfect crossings has never practiced catching a slip; paying them a bonus for staying upright teaches recovery, unless you only reward speed and they sprint off the wire.
5. **What would disprove it:** If a pure supervised imitation policy trained only on clean demonstrations recovers reliably from unmodeled falls without interactive reward feedback, or if optimizing a loose proxy score never produces shortcut exploits as optimization power grows, this explanation is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A delivery driver memorizing a veteran's route gets lost after one road closure, whereas a driver scored on on-time deliveries learns detours—unless the bonus only counts miles driven, tempting them to take useless loops.
- **Where the analogy breaks:** A human driver already shares common sense about traffic laws and customer intent, whereas an RL agent has zero unwritten common sense and will exploit any loophole in the numerical reward.
- **Boundary / counterexample:** RL is unnecessary and harmful when exact ground-truth labels are available (car license plate identification), when a simple perception-to-control rule suffices (keeping following distance), or when the task is pure prediction with no sequential action (Expected Goals).
- **Transfer puzzle:** A warehouse team trains a robotic arm purely by copying human pick-and-place recordings. In production, boxes occasionally slide slightly crooked and the arm freezes. The team switches to RL and pays +1 every time the gripper touches a box. *Predict what happens under the new score and name the missing guard needed to fix it.*
  - *Strong answer:* Predicts the arm will repeatedly tap or hover on boxes to farm touch points (reward hacking) instead of placing them, and recommends tying the score to verified placement plus bounded shaping or supervised warm-start so it learns recovery without a touch-farming shortcut.
  - *Common misconception:* Assumes more touch-reward training steps will automatically teach full box placement, or assumes collecting clean recordings alone will teach recovery from unseen slips.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Distribution Shift (Compounding Error)** (a small mistake pushing the learner into situations missing from the expert copy set), **Reward Hacking** (finding a cheap shortcut that raises the score while violating the real goal), **Sparse Reward & Reward Shaping** (a strict true score that gives zero feedback on most tries, versus careful intermediate hints that keep learning moving), **On-Policy / Off-Policy / Offline / Online RL** (whether new trials come from the current rule, older rules, frozen past logs, or live decisions during deployment)
- **Source:** `research/deep-surveys/01-when-real-world-rl-and-problem-formulation.md` (SHA-256: `af4047fc8c1ac21d…`)
- **What proof does not establish:** The lectures do not establish a universal formula for reward shaping or prove that any specific shaping term eliminates reward hacking across arbitrary environments.
