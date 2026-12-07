# Why can one oversized habit change ruin every lesson you learn afterward?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** step, habit, fence, drift, poison

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does one oversized update collapse a learning agent's future data, and how do step limits keep training stable without expensive math?

In active learning, your current habit decides which practice situations you see next, so one huge step can wreck your habit and poison every batch of practice data after it. Putting a fence on how far behavior can shift in one round stops that collapse while letting you reuse each batch safely. The answer changes when your fence only stops pushing instead of pulling you back, because repeated small nudges can still drift past the fence.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Replaced unconstrained policy gradient updates with behavior-space step constraints: KL-bounded Trust Region Policy Optimization (TRPO), first-order Proximal Policy Optimization (PPO) ratio clipping, and modern variants (SAC, GRPO, DPO) from Lecture 04 and Exercise 1.
2. **Why it helps:** Bounding the probability shift between old and new policies keeps visited states close to the rollout distribution where the local advantage surrogate stays accurate, preventing catastrophic policy collapse across multi-epoch minibatch reuse.
3. **Why that matters:** Enforces a strict boundary constraint in policy space rather than raw parameter space, because a tiny weight change in a steep region can cause an extreme behavior jump that corrupts future rollouts.
4. **Simple picture:** A hiker descending a foggy ridge ties a short leash to their last safe foothold: a fixed shoe-size step is safe on flat ground but deadly on a cliff edge, so they limit how much their footing changes at once.
5. **What would disprove it:** If unconstrained multi-epoch policy gradient updates without KL bounds, ratio clipping, or tiny learning rates maintain monotonic return growth on CartPole and LunarLander without policy collapse, this explanation is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A chef tweaking a restaurant menu changes only one spice ratio per week so returning diners give honest feedback, instead of replacing the entire menu overnight and driving away the customers who would tell them what worked.
- **Where the analogy breaks:** A chef can inspect customer reactions and reverse a bad menu immediately, whereas PPO's clip only zeroes the gradient outside the band and applies zero restoring force if optimizer momentum carries weights further away.
- **Boundary / counterexample:** PPO clipping is not a true trust region: outside the clip band the gradient is zero, so nothing pulls ratios back if momentum or multiple epochs cause drift. Practical TRPO also loses its exact monotonic guarantee once estimated advantages and mean KL replace exact advantages and max-state KL.
- **Transfer puzzle:** An automated ad-bidding agent collects one hour of live auction logs and runs 20 aggressive gradient passes on that same hour to maximize estimated profit, using only a flat cap on how much each bid's reward weight can grow. *Predict how the bidding rule can still blow up across the 20 passes and name the missing diagnostic guard.*
  - *Strong answer:* Predicts that zeroing the gradient outside a cap does not pull drifting bids back, so 20 passes can push the bidding distribution far from the logged hour and poison the next hour's auctions; recommends monitoring actual KL divergence and stopping epochs early.
  - *Common misconception:* Believes that a ratio clip mathematically guarantees the bidding distribution can never leave the safe region regardless of epoch count.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **KL Divergence Trust Region (TRPO)** (a formal fence measured in action-probability shift rather than raw weight distance), **Clipped Surrogate Objective (PPO)** (a cheap first-order fence that stops rewarding ratio changes once they cross the safe band), **Group Relative Policy Optimization (GRPO)** (replacing a learned score-guesser with the average score of a group of tries on the same prompt), **Reference KL Regularization (RLHF / DPO)** (a tether back to a frozen starting habit to stay sane, distinct from the step-to-step update fence)
- **Source:** `research/deep-surveys/03-trust-regions-ppo-and-policy-stability.md` (SHA-256: `298228ad533904ca…`)
- **What proof does not establish:** Does not prove that PPO clipping alone outperforms TRPO without code-level engineering choices (Engstrom et al., 2020; Huang et al., 2022) or that PPO solves sparse-reward exploration tasks like MountainCar-v0 out of the box.
