# Deep Survey 03: Trust Regions, PPO, and Modern Policy Stability

## Provenance & Inspection Scope
- **Primary Source 1:** `raw-material/auto-ingested/04.txt` (Lecture 04: *Don't Move Too Far: Trust regions, PPO, and policy gradients today*, Gal Dalal, NVIDIA Research, Oct 11, 2026; 29 pages)
  - **SHA-256:** `edb38e48786810c7417703fd609d2bfaa8f8a28e383dc5e5c559316beb164f62`
  - **Inspection Scope:** `complete_source_read`
- **Primary Source 2:** `raw-material/exercises/ex1-ppo-README.md` (Exercise 1: *Toy PPO — Policy Gradient from REINFORCE to PPO*, Ido Greenberg, NVIDIA Research; 129 lines)
  - **SHA-256:** `9b87be06abf728bdb6f25b8b1baf4de76815634fc981ff38208ec4b346e6b753`
  - **Inspection Scope:** `complete_source_read`
- **Core Fundamental Limit:** `boundary_constraint`

---

## 1. Why Step Size Is Everything in RL
Lecture 04 (`04.txt`, Pages 3–7) isolates the structural difference between supervised gradient steps and policy gradient steps:
- **Data-policy coupling (`04.txt`, Page 4):** In supervised learning, the dataset is fixed, so one bad gradient step costs one step. In RL, $\pi \rightarrow \text{data} \rightarrow \text{gradient} \rightarrow \pi$: one bad update collapses the policy, which poisons the next batch of collected rollouts.
- **Parameter distance vs. Policy distance (`04.txt`, Pages 5–6):** A tiny change $\|\Delta\theta\|$ in weights can produce a drastic jump in action probabilities where $\pi_\theta$ is steep, while lowering the global learning rate stalls training where $\pi_\theta$ is flat. Therefore, step size must be measured in **policy space** via mean KL divergence averaged over visited states, whose Hessian is the Fisher information matrix $F$ (natural gradient; Kakade, 2001).
- **Local Surrogate Objective (`04.txt`, Page 7):** To reuse trajectories collected by $\pi_{\text{old}}$, policy optimization scores a candidate $\pi_\theta$ using the probability ratio $r_\theta(a \mid s) = \pi_\theta(a \mid s) / \pi_{\text{old}}(a \mid s)$ weighted by estimated advantage $\hat{A}$. To first order, $J(\theta) \approx J(\theta_{\text{old}}) + \kappa L(\theta)$ with $\kappa = 1/(1-\gamma)$, and $L(\theta_{\text{old}}) = 0$ for exact $A$. However, far from $\theta_{\text{old}}$, the state visitation distribution diverges and the surrogate loses validity — it can only be trusted inside a local neighborhood.

---

## 2. TRPO: Formal Trust-Region Constraint and Practical Bottlenecks
Lecture 04 (`04.txt`, Pages 8–12) reviews Trust Region Policy Optimization (Kakade & Langford, 2002; Schulman et al., 2015):
- **Lower-bound guarantee (`04.txt`, Page 9):** Maximizing a surrogate lower bound that is tight at $\theta_{\text{old}}$ ($L=0, \text{KL}=0$) guarantees monotonic improvement of $J(\theta)$ in theory — provided exact advantages $A$ and max-state KL are used. Practical TRPO uses estimated $\hat{A}$ and mean KL, so the exact guarantee no longer holds.
- **Scale-invariant threshold (`04.txt`, Page 10):** Replacing an uncalibrated penalty coefficient $C$ with a KL budget $\delta \approx 0.01$ gives a task-agnostic constraint in KL units.
- **Four-step TRPO update (`04.txt`, Page 11):** (1) Collect rollout with $\pi_{\text{old}}$ and estimate gradient $g$; (2) Run ~10 Conjugate Gradient (CG) iterations to solve $Fx = g$ using Hessian-vector products without forming $F$; (3) Scale the step to match quadratic KL budget $\delta$; (4) Perform backtracking line search ($\Delta\theta, \frac{1}{2}\Delta\theta, \frac{1}{4}\Delta\theta, \dots$) verifying actual mean $\text{KL} \le \delta$ and $L$ improvement.
- **Why the field moved on (`04.txt`, Page 12):** TRPO is expensive (CG + line search every update), rigid (awkward with shared actor-critic networks and dropout), and incompatible with standard minibatch first-order SGD / Adam pipelines.

---

## 3. PPO: First-Order Approximations, Drift, and Implementation Reality
Lecture 04 (`04.txt`, Pages 13–20) presents Proximal Policy Optimization (PPO) as achieving TRPO-like stability with plain first-order SGD:
1. **Option A — Adaptive KL Penalty (`04.txt`, Page 14):** Double $\beta$ when $\text{KL} > 1.5\delta$, halve $\beta$ when $\text{KL} < \delta / 1.5$. Notably, a related KL-regularized objective against a frozen reference policy $\pi_{\text{ref}}$ (not $\pi_{\text{old}}$) underpins RLHF and DPO.
2. **Option B — Clipped Surrogate Ratio (`04.txt`, Pages 15–17):** Reuse a rollout of $N=4096$ steps for $K=10$ epochs of minibatch size $256$ using `ppo_loss(old_logp, logp, A) + 0.5 * value_loss(V, R)` with gradient-norm clipping (`0.5`) and normalized GAE advantages.
3. **Critical Caveat — Clipping Is NOT a True Trust Region (`04.txt`, Page 16):** Outside $[1-\epsilon, 1+\epsilon]$, the clipped surrogate has zero gradient, meaning *nothing pulls the ratio $r_\theta$ back* if momentum or multi-epoch updates push it past the boundary. Over $K$ epochs, ratios and KL can still drift; the practical fix is monitoring KL and stopping early (citing Wang et al., 2019; Engstrom et al., 2020).
4. **Code-Level Details (`04.txt`, Page 18):** Citing Huang et al. (2022, *37 implementation details of PPO*) and Engstrom et al. (2020), much of PPO's empirical edge over TRPO comes from engineering choices rather than clipping alone: advantage normalization, observation/reward normalization, orthogonal initialization, learning-rate annealing, gradient-norm clipping, distinguishing timeouts from true terminals, separate actor/critic networks, and avoiding value clipping (which often hurts).
5. **Diagnostics & Step-Size Knobs (`04.txt`, Pages 19–20):**
   - Healthy telemetry rules of thumb: `approx KL` $\approx 0.01\text{–}0.02$, `clip fraction` $\approx 0.1\text{–}0.3$, `explained variance` $\to 1$, slow steady `entropy` decay, decreasing `value loss`, rising `episode return`.
   - Every hyperparameter in `toy-ppo` governs effective step size: `clip ε = 0.2`, `epochs K = 10`, `lr = 1e-4`, `minibatch = 256`, `rollout N = 4096`, `GAE λ = 1.0`.

---

## 4. Hands-On Verification in Exercise 1 (`ex1-ppo`)
`raw-material/exercises/ex1-ppo-README.md` (Lines 1–129) operationalizes the progression from REINFORCE to PPO in `main.py` across five compact student TODOs:
1. `collect_rollout_step` (8–10 lines): one agent-environment interaction step.
2. `compute_returns` (5–9 lines): discounted future returns from each timestep.
3. `compute_reinforce_loss` (1–2 lines): vanilla policy gradient loss.
4. `compute_value_loss` (1–2 lines): value function regression loss.
5. `compute_ppo_loss` (3–4 lines): PPO's clipped surrogate objective.

Students unit-test their functions (`tester.py`), train REINFORCE vs. PPO on `CartPole-v1` and `LunarLander-v3` (expected 8–15 min on CPU), and explore optional extensions on `MountainCar-v0` (sparse-reward failure mode), GAE-$\lambda$ re-implementation, and an intermediate Actor-Critic comparison (`extensions.actor_critic`).

---

## 5. Policy Gradients Today: Scale, Off-Policy, and LLMs
Lecture 04 (`04.txt`, Pages 21–28) traces how the same two principles — *estimate the advantage well* and *don't move the policy too far* — unify modern RL:
- **Massively parallel simulation (`04.txt`, Page 22):** Isaac Gym (Rudin et al., 2021) runs thousands of parallel environments on 1 GPU, learning to walk in minutes; when samples are nearly free, on-policy waste matters less than huge-batch stability.
- **Off-policy continuous control (`04.txt`, Page 23):** SAC (Haarnoja et al., 2018) and TD3 (Fujimoto et al., 2018) use replay buffers and Q-reparameterized gradients when real samples are expensive, trading away PPO's tuning simplicity.
- **PPO for LLMs (`04.txt`, Page 24):** Distinguishes KL to $\pi_{\text{old}}$ (*step small*) from KL to frozen $\pi_{\text{ref}}$ (*stay sane*), highlighting the 4-model memory pain point (Policy, Reference, Reward model, Critic).
- **GRPO (`04.txt`, Pages 25–26):** Replaces the critic with a group of $G$ sampled completions per prompt, using the group mean as a Monte-Carlo baseline (Shao et al., 2024, DeepSeekMath; Ahmadian et al., 2024, RLOO). Works well for verifiable math/code rewards; notes refinements in **Dr. GRPO** (Liu et al., 2025: drop std and length normalization biases) and **DAPO** (Yu et al., 2025: clip-higher, skip all-same-reward groups).
- **DPO (`04.txt`, Page 27):** Solves for the reward analytically from the optimal KL-regularized RLHF policy via Bradley–Terry (Rafailov et al., 2023), removing the RL loop, sampling, and critic — at the cost of being purely offline with no exploration.

---

## 6. Evidence Boundaries
- Lecture 04 synthesizes theoretical results and empirical rules of thumb from published papers without reporting new raw training logs; `ex1-ppo-README.md` specifies the exercise structure and expected CPU runtime (8–15 minutes) without publishing final score tables.
