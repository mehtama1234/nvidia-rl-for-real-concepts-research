# How do you know which early move helped when the final score arrives much later?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** delay, credit, guess, noise, compare

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How can a learner credit an early decision when rewards arrive many steps later and there are too many situations to list in a table?

When a final score arrives after a long delay, waiting until the end fills your feedback with later luck and noise, hiding which early move deserves credit. Instead, you keep a running guess of how good each situation is and compare what happened next against that guess. The answer changes when your running guess is very wrong, because relying too heavily on a bad guess trades away late noise for steady bias.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Moved from tabular Bellman dynamic programming and Q-learning to neural value/policy approximation with reward-to-go, baselines, 1-step advantage, and Generalized Advantage Estimation (GAE) across Lectures 02 and 03.
2. **Why it helps:** Passing value estimates one step backward via Bellman backups and subtracting a state baseline removes irrelevant past rewards and averages out downstream random events, shrinking the variance of each parameter update.
3. **Why that matters:** Directly addresses the feedback-or-delay limit: delayed outcomes entangle an early action with every subsequent action and random event, while finite tables cannot store values when state spaces explode.
4. **Simple picture:** A soccer coach judging a midfielder's through-ball does not wait to see if the striker slips in front of goal; they judge how much the pass improved the team's scoring position right after the ball arrives.
5. **What would disprove it:** If full-episode undiscounted returns without baselines or temporal-difference bootstrapping consistently match or beat baseline-subtracted GAE updates on long-horizon noisy tasks with equal sample budgets, this causal account is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A chess coach rates a quiet opening move by checking whether the next board position looks stronger than before, rather than waiting fifty moves to see if the player blunders in the endgame.
- **Where the analogy breaks:** A human chess coach already knows how to evaluate positions accurately, whereas in RL the position evaluator is learned at the same time as the player, so early evaluation errors can bias the player's updates.
- **Boundary / counterexample:** Tabular Bellman contraction guarantees convergence only when every state-action pair is represented and visited sufficiently; Lecture 02 Page 72 explicitly warns that with restricted function approximation classes, convergence is no longer guaranteed.
- **Transfer puzzle:** A hospital scheduling system adjusts morning nurse assignments, but patient discharge satisfaction is only recorded three days later after multiple shift handoffs and unexpected emergencies. *Predict why updating the morning scheduler purely from 3-day discharge scores will fluctuate wildly, and name the missing guard that balances speed and accuracy.*
  - *Strong answer:* Explains that 3-day scores mix morning choices with later shifts and random emergencies (delayed aleatoric noise), and proposes an intermediate shift-end state baseline plus a tunable multi-step blend (GAE-like) while monitoring evaluator bias.
  - *Common misconception:* Assumes averaging more 3-day scores with zero baseline is equally fast, or assumes an unverified intermediate rating completely eliminates error without introducing bias.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Bellman Contraction Operator** (the step-by-step rule that pulls running guesses closer to the true long-term score at rate gamma), **Reward-to-Go (REINFORCE)** (giving credit only from future scores after a move, ignoring past scores), **Actor-Critic Baseline** (comparing each outcome against the average guess for that state so mediocre moves are not praised), **Generalized Advantage Estimation (GAE)** (a dial that blends short-horizon guess comparisons with longer delayed outcomes to trade noise against bias)
- **Source:** `research/deep-surveys/02-foundations-bellman-and-value-approximation.md` (SHA-256: `b1ee35f9ed6eeb38…`)
- **What proof does not establish:** Tabular contraction and Robbins-Monro convergence proofs do not extend automatically to nonlinear neural function approximators such as DQN or deep Actor-Critic.
