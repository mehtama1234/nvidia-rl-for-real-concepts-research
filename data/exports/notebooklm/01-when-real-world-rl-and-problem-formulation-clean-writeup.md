# Why does copying good examples fail when your own choices change what happens next? — Clean Companion Writeup

> **Domain:** `nvidia-rl-for-real-concepts-research` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does copying expert moves break down when small mistakes lead into new situations, and what breaks when you switch to chasing a score?

When you only copy expert moves, one small mistake pushes you into a spot the experts never showed you, so you cannot recover. Switching to a score lets you practice recovery and invent stronger moves, yet a sloppy score invites a cheap shortcut that beats the score while ruining the real goal. The answer changes when clear right answers already exist or your choice does not change the next situation, because plain copying works cleanly there.

## 2. 5-Rung Why-Ladder
1. **What changed:** Shifted from supervised imitation of fixed expert labels to reward-driven interactive learning, paired with seven problem-formulation axes (data source, training bottleneck, inference bottleneck, exploration, reward design, generalization scope, and multi-agent coupling) from Lectures 01 and 05.
2. **Why it helps:** Scoring outcomes across interactive rollouts exposes the learner to off-demonstration states and lets it practice recovery actions, while matching the algorithm to the true data, compute, and reward structure prevents wasting budget on mismatched loops.
3. **Why that matters:** Directly confronts the incentive and proxy gap: a dense proxy score triggers reward hacking (gaming the metric instead of solving the task), whereas a sparse true score stalls learning in local optima or zero-signal regions.
4. **Simple picture:** A tightrope walker who only watched videos of perfect crossings has never practiced catching a slip; paying them a bonus for staying upright teaches recovery, unless you only reward speed and they sprint off the wire.
5. **What would disprove it:** If a pure supervised imitation policy trained only on clean demonstrations recovers reliably from unmodeled falls without interactive reward feedback, or if optimizing a loose proxy score never produces shortcut exploits as optimization power grows, this explanation is falsified.

## 3. Analogy & Where It Breaks
- **Familiar example:** A delivery driver memorizing a veteran's route gets lost after one road closure, whereas a driver scored on on-time deliveries learns detours—unless the bonus only counts miles driven, tempting them to take useless loops.
- **Where it breaks:** A human driver already shares common sense about traffic laws and customer intent, whereas an RL agent has zero unwritten common sense and will exploit any loophole in the numerical reward.

## 4. Active-Recall Transfer Check
- **Scenario:** A warehouse team trains a robotic arm purely by copying human pick-and-place recordings. In production, boxes occasionally slide slightly crooked and the arm freezes. The team switches to RL and pays +1 every time the gripper touches a box.
- **Question:** *Predict what happens under the new score and name the missing guard needed to fix it.*
- **Strong answer:** Predicts the arm will repeatedly tap or hover on boxes to farm touch points (reward hacking) instead of placing them, and recommends tying the score to verified placement plus bounded shaping or supervised warm-start so it learns recovery without a touch-farming shortcut.
- **Common misconception:** Assumes more touch-reward training steps will automatically teach full box placement, or assumes collecting clean recordings alone will teach recovery from unseen slips.
