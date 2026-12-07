# Why can one oversized habit change ruin every lesson you learn afterward? — Clean Companion Writeup

> **Domain:** `nvidia-rl-for-real-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does one oversized update collapse a learning agent's future data, and how do step limits keep training stable without expensive math?

In active learning, your current habit decides which practice situations you see next, so one huge step can wreck your habit and poison every batch of practice data after it. Putting a fence on how far behavior can shift in one round stops that collapse while letting you reuse each batch safely. The answer changes when your fence only stops pushing instead of pulling you back, because repeated small nudges can still drift past the fence.

## 2. 5-Rung Why-Ladder
1. **What changed:** Replaced unconstrained policy gradient updates with behavior-space step constraints: KL-bounded Trust Region Policy Optimization (TRPO), first-order Proximal Policy Optimization (PPO) ratio clipping, and modern variants (SAC, GRPO, DPO) from Lecture 04 and Exercise 1.
2. **Why it helps:** Bounding the probability shift between old and new policies keeps visited states close to the rollout distribution where the local advantage surrogate stays accurate, preventing catastrophic policy collapse across multi-epoch minibatch reuse.
3. **Why that matters:** Enforces a strict boundary constraint in policy space rather than raw parameter space, because a tiny weight change in a steep region can cause an extreme behavior jump that corrupts future rollouts.
4. **Simple picture:** A hiker descending a foggy ridge ties a short leash to their last safe foothold: a fixed shoe-size step is safe on flat ground but deadly on a cliff edge, so they limit how much their footing changes at once.
5. **What would disprove it:** If unconstrained multi-epoch policy gradient updates without KL bounds, ratio clipping, or tiny learning rates maintain monotonic return growth on CartPole and LunarLander without policy collapse, this explanation is falsified.

## 3. Analogy & Where It Breaks
- **Familiar example:** A chef tweaking a restaurant menu changes only one spice ratio per week so returning diners give honest feedback, instead of replacing the entire menu overnight and driving away the customers who would tell them what worked.
- **Where it breaks:** A chef can inspect customer reactions and reverse a bad menu immediately, whereas PPO's clip only zeroes the gradient outside the band and applies zero restoring force if optimizer momentum carries weights further away.

## 4. Active-Recall Transfer Check
- **Scenario:** An automated ad-bidding agent collects one hour of live auction logs and runs 20 aggressive gradient passes on that same hour to maximize estimated profit, using only a flat cap on how much each bid's reward weight can grow.
- **Question:** *Predict how the bidding rule can still blow up across the 20 passes and name the missing diagnostic guard.*
- **Strong answer:** Predicts that zeroing the gradient outside a cap does not pull drifting bids back, so 20 passes can push the bidding distribution far from the logged hour and poison the next hour's auctions; recommends monitoring actual KL divergence and stopping epochs early.
- **Common misconception:** Believes that a ratio clip mathematically guarantees the bidding distribution can never leave the safe region regardless of epoch count.
