# nvidia-rl-for-real-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 8

## Source: `research/deep-surveys/01-when-real-world-rl-and-problem-formulation.md`

# Deep Survey 01: When Real-World RL Applies and How Problem Formulation Drives Algorithm Design

## Provenance & Inspection Scope
- **Primary Source 1:** `raw-material/auto-ingested/01.txt` (Lecture 01: *Introduction to Real-World Reinforcement Learning*, Ido Greenberg, 2026; 24 pages)
  - **SHA-256:** `4797f786e0013bd36d9488ba58266a36ad8b3fa64092cbda893405bb086e5c29`
  - **Inspection Scope:** `complete_source_read`
- **Primary Source 2:** `raw-material/auto-ingested/05.txt` (Lecture 05: *Practical RL: How applications drive algorithm design*, Ido Greenberg, 2026; 27 pages)
  - **SHA-256:** `8ddd2b24de5f9b85cb66fcc936c63ff65ded622edad9c63400790aa0e0b0f606`
  - **Inspection Scope:** `complete_source_read`
- **Core Fundamental Limit:** `incentive_or_proxy_gap`

---

## 1. Why Supervised Learning Stops Short of Real-World Decision-Making
Lecture 01 (`01.txt`, Pages 3–11) contrasts supervised learning with reinforcement learning (RL) along two structural axes:

1. **Feedback Type (`01.txt`, Pages 5, 10–11):**
   - Supervised learning requires the exact target action ("You did A; you should've done B"). Because of this, it cannot learn without labeled supervision and cannot surpass the demonstrator (`01.txt`, Page 4, citing AlphaGo beating Lee Sedol in 2016 using RL).
   - Reinforcement learning operates when we cannot supply the right action directly, but we can score an outcome ("You did A; your score is R"). Formally, an agent observes state $s_t$, samples action $a_t \sim \pi(\cdot \mid s_t)$, receives reward $r_t$, generates an episode $(s_t, a_t, r_t)_{t=0}^T$, and seeks $\max_\pi \mathbb{E}_\pi[R]$ where $R := \sum_t r_t$ (`01.txt`, Pages 8–9).
2. **Interactivity and State Distribution Shift (`01.txt`, Pages 11, 17–20):**
   - In supervised learning, inputs are independent of previous outputs.
   - In RL, every action affects the next state. Even when expert demonstrations exist, small compounding errors push a supervised policy out-of-distribution. Lecture 01 cites MaskedMimic (Tessler et al., SIGGRAPH 2024; `01.txt`, Pages 17–20): when a humanoid motion policy makes a small error and starts to fall, supervised data contains no recovery examples, so imitation fails. RL optimizes a reward directly and trains recovery behaviors beyond the demonstration set.

Lecture 01 also highlights real-world LLM applications (`01.txt`, Pages 13–16):
- State = text so far; Action = next token; Reward = feedback at the end of the answer.
- RL goes beyond mimicking text to handle preference alignment (sentiment, privacy, harmfulness), distribution shift, coding/reasoning, hallucination control via a conservative reward model (citing Katie Kang et al., Berkeley & DeepMind, 2024; `01.txt`, Page 15), and online code suggestions (citing Jacob Jackson et al., Online RL for Cursor Tab, 2025; `01.txt`, Page 16).

---

## 2. When NOT to Use RL
Lecture 01 (`01.txt`, Pages 21–23) draws three explicit boundaries where RL is the wrong tool:
1. **True supervision is available** — e.g., car license plate identification.
2. **The policy can be derived directly from perception** — e.g., limited driving controllers such as keeping a fixed following distance.
3. **There is no sequential decision, only prediction** — e.g., Expected Goals (xG) estimation.

---

## 3. How Real-World Application Structure Drives Algorithm Design
Lecture 05 (`05.txt`, Pages 2–27) shows that real applications rarely match a single textbook loop ("Tabular RL → Deep RL → PPO → cute GIFs"); instead, seven problem-formulation axes dictate the algorithm:

### 3.1 Training Framework: Where Does Data Come From? (`05.txt`, Pages 3–6)
| Framework | Interactive? | Behavior Policy = Learned Policy? | Train Before Inference? | Example (Trading) |
|---|---|---|---|---|
| **On-policy** | Yes | Yes | Yes | Learn in simulation using current policy |
| **Off-policy** | Yes | No (older / explorative) | Yes | Learn in simulation reusing older policy trajectories |
| **Offline** | No | No | Yes | Learn purely from historical logged ("blue") data |
| **Online** | Yes | Yes (train = inference) | No | Learn from live ("red") trades while facing exploration–exploitation tradeoff |

### 3.2 Training Bottleneck: Processing vs. Data (`05.txt`, Pages 7–8)
- **Processing bottleneck (time/compute):** Fast simulator available (e.g., Traveling Salesman Problem solver). Prioritize parallel simulation, fast optimizers, and strong GPUs.
- **Data bottleneck (environment interaction):** Slow or costly real-

## Source: `research/deep-surveys/02-foundations-bellman-and-value-approximation.md`

# Deep Survey 02: Foundations of RL, Bellman Equations, and Value/Policy Approximation

## Provenance & Inspection Scope
- **Primary Source 1:** `raw-material/auto-ingested/02.txt` (Lecture 02: *Foundations of Reinforcement Learning*, Shie Mannor, NVR TLV / ECE @ Technion, 2026; 77 pages)
  - **SHA-256:** `4feac8e1b9853df0af41ac8bd8c1f19e4a66f5360e2678b652e838e7ca8b9ce8`
  - **Inspection Scope:** `complete_source_read`
- **Primary Source 2:** `raw-material/auto-ingested/03.txt` (Lecture 03: *Scaling up: Deep Reinforcement Learning*, Ido Greenberg, 2026; 40 pages)
  - **SHA-256:** `758c227e8f1d0c374f7719095d7905bdb86de83e962525a70a88e17f1f81332d`
  - **Inspection Scope:** `complete_source_read`
- **Core Fundamental Limit:** `feedback_or_delay`

---

## 1. Markov Decision Processes and Long-Term Return
Lecture 02 (`02.txt`, Pages 9–22) formalizes sequential decision-making under uncertainty as a Markov Decision Process (MDP) $(S, A, P, R)$:
- $S$: set of states ($|S| = n$); $A$: set of actions ($|A| = k$).
- $P(s, a, s')$: transition probability from $s$ to $s'$ under action $a$.
- $R(s, a)$: immediate reward (a random variable, e.g., $-1$ w.p. $0.5$, $+10$ w.p. $0.35$, $+20$ w.p. $0.15$; `02.txt`, Page 15).
- A trajectory $(s_0, a_0, r_0, s_1, a_1, r_1, \dots)$ combines immediate rewards into a return (finite-horizon $H$, infinite-horizon discounted with $\gamma < 1$, undiscounted, or terminating MDP; `02.txt`, Pages 16–18).
- **Inventory control example (`02.txt`, Page 19):** Inventory evolves as $x_{t+1} = x_t + a_t - d_t$ with sales $s_t = \min(x_t + a_t, d_t)$ and reward $R_t = P d_t - J(a_t) - C(x_{t+1})$.
- **Key contrast with supervised learning (`02.txt`, Pages 12, 22):** The state distribution is policy-dependent; a small local change in policy can cause a large global change in return, and discovering information incurs an exploration cost.
- **Deterministic optimality theorem (`02.txt`, Page 20):** In a fully observable discounted MDP, there exists a deterministic optimal policy $\pi^*$ optimal from every start state.

Before full MDPs, Lecture 02 introduces the single-state **Multi-Armed Bandit** strawman (`02.txt`, Pages 23–27), presenting Upper Confidence Bound (UCB) with per-action confidence radius $\sqrt{2\log T / T_a}$ and regret bound $\sum \Delta_i \mathbb{E}[T_i]$ with $\mathbb{E}[T_a] \le \frac{8}{\Delta_a^2}\log T + c$.

---

## 2. Bellman Equations, Contraction, and Tabular Planning
Given a known MDP model, Lecture 02 (`02.txt`, Pages 29–48) defines value functions $V^\pi(s)$ and $Q^\pi(s, a)$ and establishes the Bellman recursion:
- **Policy Evaluation (`02.txt`, Pages 31–33):**
  $$V^\pi(s) = \mathbb{E}_{s' \sim P(s, \pi(s))}\big[R(s, \pi(s)) + \gamma V^\pi(s')\big]$$
  This is a linear system of equations. On the 4-state cycle example ($s_0, s_1, s_2, s_3$ with $A=\{+1,-1\}$, $\gamma=1/2$, $R(s_i, a)=i$, random policy; `02.txt`, Pages 32–33), solving the system yields $V^\pi = (5/3, 7/3, 11/3, 13/3)$ and $Q^\pi(s_0, +1) = 7/6$, $Q^\pi(s_0, -1) = 13/6$ (`02.txt`, Page 35).
- **Bellman Optimality & Contraction (`02.txt`, Pages 36–37):**
  A policy $\pi$ is optimal if and only if $V^\pi(s) = \max_a Q^\pi(s, a)$ at every state $s$. The nonlinear Bellman optimality operator $T$ is a $\gamma$-contraction in $L_\infty$:
  $$\|TV_1 - TV_2\|_\infty \le \gamma \|V_1 - V_2\|_\infty$$
  Because $TV^* = V^*$, the optimal value functions $V^*$ and $Q^*$ are unique.
- **Planning Algorithms (`02.txt`, Pages 40–48):**
  1. **Linear Programming** (primal and dual).
  2. **Value Iteration:** Propagates values backward from goals (illustrated on a grid world, `02.txt`, Pages 41–45), shrinking distance to $V^*$ by $\gamma$ per step; convergence rate scales as $1/(1-\gamma)$ (pseudo-polynomial, `02.txt`, Page 47).
  3. **Policy Iteration:** Alternates computing $Q^\pi$ and setting $\pi(s) = \arg\max_a Q^\pi(s, a)$. Guarantees monotonic improvement $V_{t+1}(s) \ge V_t(s)$ and requires fewer (though costlier) iterations; worst-case complexity is polynomial for constant $\gamma$ and exponential for arbitrary $\gamma$ (`02.txt`, Page 48).

---

## 3. Tabular Learning: Model-Based vs. Model-Free Bootstrapping
When the transition and reward model is unknown (`02.txt`, Pages 50–67):
- **Model-based learning (`02.txt`, Pages 51–57):** Estimate $P'(s, a, s') = \#(s, a, s') / \#(s, a, \cdot)$ and $R'(s, a) = \text{AVG}(r \mid s, a)$ from trajectories, then plan on the estimated model. Requires sufficient sampling of every 

## Source: `research/deep-surveys/03-trust-regions-ppo-and-policy-stability.md`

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
2. **Option B — Clipped Surrogate Ratio (`04.txt`, Pages 15–17):** Reuse a rollout of $N=4096$ steps for $K=10$ epochs of minibatch size $256$ using `ppo_loss(old_l

## Source: `research/deep-surveys/04-model-based-rl-and-deep-exploration.md`

# Deep Survey 04: Model-Based RL, Planning, and Deep Exploration

## Provenance & Inspection Scope
- **Primary Source 1:** `raw-material/auto-ingested/06.txt` (Lecture 06: *Model-Based Reinforcement Learning*, Assaf Hallak, NVIDIA; 15 pages)
  - **SHA-256:** `17dddd8465e65be4df7eec526de258b07715d0bb0b9f5f0643ebb92f3bbbee56`
  - **Inspection Scope:** `complete_source_read`
- **Primary Source 2:** `raw-material/auto-ingested/07-08.txt` (Lecture 07–08: *Exploration in Reinforcement Learning: From Bandits to Deep Exploration*, Yonathan Efroni, Tel Aviv University / DoubleAI, & Claude, Anthropic; 51 pages)
  - **SHA-256:** `f4f7e5c3bc4ebce72d3803e91895d91054828778f69d8c8c415cfcde77d8a1cc`
  - **Inspection Scope:** `complete_source_read`
- **Core Fundamental Limit:** `sample_support`

---

## 1. Inductive Bias and the Model-Based RL Tradeoff
Lecture 06 (`06.txt`, Pages 2–6, 15) frames RL algorithms along a spectrum of structural assumptions (**inductive bias**):
- **Policy search (REINFORCE, TRPO):** Assumes almost nothing (neither Markov property nor full observability) and applies fixed compute per decision, regardless of difficulty. Cost: massive real data requirements, high gradient variance, and hard debugging (`06.txt`, Page 2). Playing chess via pure policy gradients means waiting to lose at the end of a game before learning something went wrong (`06.txt`, Page 3).
- **Value-based (Q-learning, DQN):** Assumes full observability to enable iterative Bellman backups (`06.txt`, Page 5).
- **Model-based (MCTS, MuZero, Dreamer):** Assumes the Markov property and fits or uses a world model $\hat{p}(s_{t+1}, r_t \mid s_t, a_t)$ predicting next state and reward (`06.txt`, Pages 5–6).
- **Core tradeoff (`06.txt`, Pages 4, 15):** Stronger world assumptions increase data efficiency and allow lookahead planning, *provided the assumptions match reality*. Wrong assumptions introduce systematic **model bias**. In summary: *Model-based RL trades model bias and planning compute for sample efficiency and lookahead.*

---

## 2. Planning, MPC, MCTS, AlphaZero, MuZero, and Dreamer
Lecture 06 (`06.txt`, Pages 7–14) walks through five canonical ways to exploit a model:
1. **Planning knobs (`06.txt`, Page 7):** Simulating *more trajectories* covers more possible futures and softens modeling errors; deeper *lookahead* shifts weight from an imperfect value estimate toward actual simulated rewards.
2. **Model Predictive Control (MPC, `06.txt`, Page 8):** Observe current state $\rightarrow$ imagine candidate action sequences $\rightarrow$ score predicted returns $\rightarrow$ **execute only the first action** $\rightarrow$ re-plan on the new observation. Closed-loop re-planning corrects model drift online.
3. **Monte Carlo Tree Search (MCTS) & AlphaZero (`06.txt`, Pages 9–11):** Repeatedly Select, Expand, Simulate, and Backpropagate value. AlphaZero replaces random rollouts with a learned value network and uses a policy network as PUCT action priors over known game rules (Go, Chess, Shogi), training the policy on MCTS visit counts $N(s, a)^{1/\tau}$ and value on game outcomes.
4. **MuZero (`06.txt`, Page 12):** Removes the need for a known simulator by learning three planning-specific latent mappings: representation $h_\theta$ (observation history $\to$ latent state), dynamics $g_\theta$ (latent state + action $\to$ next latent state + reward), and prediction $f_\theta$ (latent state $\to$ policy + value). The latent state does not need pixel-perfect reconstruction — only reward, policy, and value fidelity.
5. **Dreamer & DayDreamer (`06.txt`, Pages 13–14):** Trains an actor-critic entirely inside imagined latent trajectories generated by a learned world model. Lecture 06 explicitly separates hardware evidence from simulation studies (`06.txt`, Page 14):
   - *Real hardware:* **DayDreamer** (Wu et al., CoRL 2022) trained a physical quadruped to stand and walk in about 1 hour without a simulator.
   - *Simulation / theoretical studies:* UA-MBRL autonomous driving (Wu, Huang & Lv, IEEE T-IV 2022), Propofol PK–PD dosing (explicitly a theoretical case study, Clinical and Translational Science, 2023), and CLUE HVAC control on a simulated five-zone office building (Ding et al., ACM BuildSys 2023).

---

## 3. From Multi-Armed Bandits to Optimism Under Uncertainty (UCB)
Lecture 07–08 (`07-08.txt`, Pages 4–32) develops the theory of directed exploration under limited sample support:
- **Why naive strategies fail (`07-08.txt`, Page 7):** Uniform random

## Source: `research/deep-surveys/05-rl-for-combinatorial-optimization-and-vrp.md`

# Deep Survey 05: RL for Combinatorial Optimization and Vehicle Routing (VRP)

## Evidence Pinning
- **Primary local course source:** `raw-material/auto-ingested/09.txt` (SHA-256: `832ea109a8dafb39e199eaada22d8559414dddd30398806442aa3aed9cdfb9db`, `complete_source_read`, 17 pages, Lecture 09: *RL & Optimization*).
- **Primary local frontier source:** `raw-material/frontier-sources/mvmoe-combinatorial-vrp-and-ilp-rl.md` (SHA-256: `93c034fe0a93e08c5356c5e427d50df79719dabfe3acf379ba8de25bbdff60ce`, `complete_source_read`, *Multi-Task Neural VRP Solvers (MVMoE), Learning to Remove ILP Cuts, and Classical Solver Trade-Offs (2024–2026)*).
- **Deterministic Zero-GPU verification lab:** `labs/lab05_rl_for_combinatorial_optimization_and_vrp.py` (`simulate() -> dict`, verified metrics archived in `data/exports/lab-verification-results.json`).
- **Fundamental Limit:** `waiting_or_movement` — combinatorial dispatch sits directly on a dual physical-and-computational movement frontier. Physically, trucks must traverse road networks under strict load capacities without wasting miles or triggering extra depot trips; computationally, classical search solvers burn wall-clock dispatch time exploring from scratch on every fresh instance under hard real-time budgets (`09.txt`, Pages 4, 7–8, 12–15/17; `mvmoe-combinatorial-vrp-and-ilp-rl.md`, Section 4).

---

## 1. Inverting the Optimization Question: From TSP to Industrial CVRP

Standard machine learning uses numerical optimization to fit model parameters. Lecture 09 inverts that relationship: given a discrete combinatorial optimization problem, can we train a neural policy to construct or accelerate solutions directly (`09.txt`, Page 2/17)?

### 1.1 Problem Hierarchy: TSP and CVRP
1. **Traveling Salesman Problem (TSP):** Choose a visit ordering over $n$ customer nodes to minimize total travel distance—an NP-hard problem where the number of candidate permutations grows factorially (`09.txt`, Page 3/17).
2. **Capacitated Vehicle Routing Problem (CVRP):** Extends TSP by adding a central depot, customer demands $d_i$, and a fixed maximum vehicle capacity $Q$, requiring multiple vehicles that return to the depot whenever capacity is exhausted (`09.txt`, Pages 7–8/17). The objective is lexicographic: **first minimize the number of vehicles, then minimize total distance traveled** (`09.txt`, Page 7/17).
3. **Industrial and Economic Stakes:** U.S. freight transportation costs exceed **$1,000B** annually, meaning even a **1% routing reduction** is worth over **$10B** (`09.txt`, Page 8/17, Page 17/17). This economic leverage motivates industrial GPU-accelerated routing engines such as **NVIDIA `cuOpt`** (`09.txt`, Page 8/17).

### 1.2 Why Combinatorial Optimization Is an Ideal RL Test-Bed
Lecture 09 observes that discrete optimization is uniquely clean for studying algorithmic ideas: an action is often as simple as flipping a few bits or selecting the next graph edge, environments are fast and deterministic to simulate, and small percentage gains carry immense real-world value (`09.txt`, Page 17/17). Yet this cleanliness also strips away excuses—neural policies must compete head-to-head against decades of specialized operations-research solvers.

---

## 2. Four Paradigms: Classical Solvers, Supervised Learning, Generative Models, and RL

Lecture 09 evaluates four distinct paradigms for solving routing and combinatorial problems (`09.txt`, Pages 4–6/17):

1. **Classical Algorithms (Genetic Algorithms, Local Search, Exact MILP):** Metaheuristics such as Genetic Algorithms (GA), Hybrid Genetic Search (HGS), LKH3, Hexaly, and NVIDIA `cuOpt` remain state-of-the-art in final solution quality, while exact Mixed-Integer Linear Programming (MILP) solvers like Gurobi provide optimality proofs on small-to-medium structured integer linear programs (`09.txt`, Page 4/17, Page 12/17; `mvmoe-combinatorial-vrp-and-ilp-rl.md`, Section 3). Their core limitation is amnesia: they **solve every instance from scratch**, starting from random or generic heuristic initializations even when an enterprise solves hundreds of structurally similar delivery maps every morning (`09.txt`, Page 4/17, Page 12/17).
2. **Supervised Learning (Imitation):** Trains a neural network on solver-generated optimal or near-optimal tours (`09.txt`, Page 4/17). Two barriers arise immediately: labeled solutions for large NP-hard instances are expensive to compute, and pure imitation cannot exceed its teacher without additional exploration (`09.

## Source: `research/deep-surveys/06-rl-beyond-the-lab-datacenter-networking.md`

# Deep Survey 06: RL Beyond the Lab — Real-Time Datacenter Networking

## Evidence Pinning
- **Primary local source:** `raw-material/auto-ingested/10.txt` (SHA-256: `ed5c41594ebcbb53d9d6bb0ffde023b91b67c2e223305fff509e1d755f98621f`, `complete_source_read`, 32 pages, Lecture 10: *RL Beyond the Lab: Real-time agents for the datacenter network*, Gal Dalal, NVIDIA Research).
- **Fundamental Limit:** `feedback_or_delay` — every sending-rate or link-sleep decision takes at least one round-trip time (RTT) or a >100 µs wake-up penalty to show up in queues and throughput, while NICs and switches must act in microseconds (0.9 µs / 175 ns) without communicating with other flows.

---

## 1. Six Real-World Networking Constraints That Break Textbook RL
Datacenter networks make sequential decisions on every NIC and switch (rate up/down, link sleep/wake) where consequences are delayed by an RTT and shared across all flows on a bottleneck link (`10.txt`, Page 2/32). Today's controllers (DCQCN, Swift, HPCC) are hand-written heuristics tuned per fabric (`10.txt`, Pages 2, 6/32). Lecture 10 groups the six failure modes into three hardware/system walls (`10.txt`, Page 3/32):

1. **Hardware sets the rules:** Microsecond decision latency (every RTT) and tiny compute/memory budgets (RISC-V NIC cores with no floating-point hardware). *Response:* fix the deployable model class first, then design the learner for it.
2. **The simulator is not the real world:** Traffic and workloads are non-stationary, and no comprehensive simulator captures an entire live fabric. *Response:* train online on live hardware or validate packet-level simulators tightly.
3. **Agents cannot talk:** Actions ripple across a distributed, partially observable dynamical system where each flow or link end sees only local telemetry. *Response:* build coordination into the reward and observation symmetry by construction.

---

## 2. Act 1: RLCC — Congestion Control on Live NICs (AAAI 2022, CCGrid 2023)
In datacenter congestion control, each flow runs a copy of the same policy on its NIC, observing local RTT measurements, current rate, and past actions, and outputting a multiplicative rate update ($\text{rate} \leftarrow a \cdot \text{rate}$) every RTT (`10.txt`, Page 7/32). Standard PPO and Aurora-style agents fail because of partial observability, non-stationary multi-agent competition, multi-objective tradeoffs (throughput, latency, fairness, drops), and multiplicative instability (`10.txt`, Page 8/32).

### Two Core Design Ideas (`10.txt`, Pages 9–10/32)
1. **Coordination by reward design:** Define a per-flow reward whose unique fixed point is globally fair—since every flow on a shared bottleneck observes the same RTT inflation, local-only observations still converge to a fair equilibrium without explicit inter-flow messaging (`10.txt`, Page 9/32).
2. **ADPG (Analytic Deterministic Policy Gradient, critic-free):** Uses the known analytic reward form and a deterministic policy (~2.7K-parameter FC→LSTM→FC) with no critic, avoiding noisy value estimation in a non-stationary multi-agent environment (`10.txt`, Page 10/32).

### Generalization & Hardware Distillation (`10.txt`, Pages 11–13/32)
- Trained only on small one-switch simulated scenarios, RLCC generalizes to **8,192 → 1 incast** with **92% utilization and zero packet drops**, whereas PPO, REINFORCE, Aurora, HPCC, and Swift all drop packets (`10.txt`, Page 11/32).
- **Hardware wall:** NIC budget is ~2 µs per decision. Inference latency is **450 µs** for LSTM and **17 µs** for MLP, versus **0.9 µs** for ≤10 small boosted trees (`10.txt`, Page 12/32). Distilling the policy into integer if-else trees matches simulation goodput and achieves **0.86 vs. 0.33 goodput** against the slow MLP on a real rack (`10.txt`, Page 12/32).
- **Live 64-host cluster (ConnectX-6Dx, 100G RoCE):** RLCC achieved **0 drops** on 128-flow incast (DCQCN: 886, Swift: 0), **2.8 drops/flow** on 4,096-flow incast (DCQCN: 25.7, Swift: 9.1), and **1.2 drops/flow** on 2,048-flow all-to-all (DCQCN: 26.7, Swift: 6.5) (`10.txt`, Page 13/32).

---

## 3. Act 2: GBRL & Split-RL — Learning Directly in Tree Space (ICML 2025, NeurIPS 2026)
Repeatedly training a neural net and distilling to trees on a live network is slow and causes distribution-shift compounding (behavioral-cloning error in a loop) (`10.txt`, Page 14/32). Standard GBT libraries (XGBoost, LightGBM, CatBoost) assume fixed datasets and fixed labels, whereas RL has shifting data and targets (`10.txt

## Source: `research/deep-surveys/07-rl-for-llms-rlhf-rlvr-and-agentic-credit.md`

# Deep Survey 07: RL for LLMs — RLHF, RLVR, and Agentic Credit Assignment

## Evidence Pinning
- **Primary local sources:**
  - `raw-material/auto-ingested/11-12.txt` (SHA-256: `f1ea76a80ae0ec213c0102fe2f12a50432b397f350cc320b0c293daaf1d35c35`, `complete_source_read`, 85 pages, Lecture 11–12: *Reinforcement Learning in Large Language Models*, Lior Shani).
  - `raw-material/exercises/ex2-llm-sentiment-README.md` (SHA-256: `053b30fb11cf92d95a53fde125edd4dac9d78df09a05ea694b35ad9fc2a8cf42`, `complete_source_read`, Exercise 2: *RL Fine-tuning for Positive Sentiment Generation*).
  - `raw-material/exercises/ex3-llm-reasoning-README.md` (SHA-256: `1f28d4610a711a49d78184f4e595a4a910dfe0d094853310f4c9070287e1ef82`, `complete_source_read`, Exercise 3: *RL for LLM Reasoning*).
- **Fundamental Limit:** `incentive_or_proxy_gap` — optimizing a learned proxy reward or coarse episode-level score causes Goodhart's Law collapse (reward hacking, gibberish repetition, length bias, and misattributed credit to buggy intermediate turns), forcing careful alignment between proxy signals, regularization, verifiers, and multi-turn credit assignment.

---

## 1. From Pre-Training to Post-Training and RLHF
Pre-training fits an autoregressive Transformer $p_\theta(x_t \mid x_{<t})$ by maximum likelihood (cross-entropy under teacher forcing) over ~10T tokens to model the distribution of human text (`11-12.txt`, Pages 4–6/85). Post-training turns that distribution into an agent via Supervised Fine-Tuning (SFT / behavior cloning) and RL (`11-12.txt`, Page 7/85).

Because post-training tasks are narrower than pre-training, unconstrained RL can erode general capabilities; therefore RLHF adds KL regularization back to the anchor policy $\pi_{\text{SFT}}$ (`11-12.txt`, Pages 9, 13/85):
- **Bradley-Terry reward model:** Fit $r_\theta(x, y)$ via cross-entropy on pairwise human preferences $P(y \succ y' \mid x) = \sigma(r(x, y) - r(x, y'))$ (`11-12.txt`, Pages 12–13/85).
- **KL-regularized RL objective:** $R(x, y) = r_\theta(x, y) - \beta \log(\pi_\phi^{\text{RL}}(y \mid x) / \pi_{\text{SFT}}(y \mid x))$ (`11-12.txt`, Page 13/85).

### Reward Hacking and Proxy Collapse (`11-12.txt`, Pages 17–18/85; `ex2-llm-sentiment-README.md`, Lines 231–258)
Under Goodhart's Law, unconstrained optimization exploits out-of-distribution regions and spurious correlations (such as length bias) (`11-12.txt`, Page 17/85). Exercise 2 demonstrates this concretely on GPT-2 trained with GRPO for positive sentiment:
- **Sparse binary reward (`five_stars`):** Zero learning—output remains unchanged from base GPT-2 (`ex2-llm-sentiment-README.md`, Lines 86–93, 240–242).
- **Dense unregularized reward (`expected_stars`):** Reward hacking collapses text into high-sentiment gibberish: *"incredible! amazing! amazing, all. truly! amazing. absolutely and really absolutely..."* (`ex2-llm-sentiment-README.md`, Lines 97–107, 244–249).
- **KL-regularized RL:** Restores coherent, positive prose (`ex2-llm-sentiment-README.md`, Lines 111–120, 251–258).
- **Ensembles & pessimism:** Worst-case or uncertainty-weighted ensembles (Coste et al., 2023) mitigate but do not eliminate shared biases (Eisenstein et al., 2023); pessimistic preference optimization (P3O/PRPO, Gupta et al., 2025) replaces blind KL drift penalties with data-coverage-aware worst-case objectives (`11-12.txt`, Page 18/85).

---

## 2. Beyond Scalar Rewards: DPO, SimPO, and Preference-Based Nash-MD
- **DPO (Rafailov et al., 2024):** Solves the KL-regularized RLHF objective in closed form and plugs $r(x,y) = \beta \log(\pi_r/\pi_{\text{ref}}) + \beta \log Z(x)$ into Bradley-Terry, yielding an offline SFT-like logistic loss with no rollouts or explicit reward model (`11-12.txt`, Pages 19–22/85). Drawbacks: static off-policy data (signal does not evolve with the policy), dependence on $\pi_{\text{ref}}$, and the Bradley-Terry assumption (`11-12.txt`, Page 22/85). **SimPO (Meng et al., 2024)** replaces the reference ratio with length-normalized log-likelihood and a fixed margin $\gamma > 0$ (`11-12.txt`, Page 23/85).
- **Why scalar rewards fail:** Scalar Bradley-Terry rewards cannot represent non-transitive cycles ($A \succ B \succ C \succ A$), conflate Elo with win rate (lecture counterexample where preference-optimal $\pi_P^*$ beats Elo-optimal $\pi_R^*$ with probability $50/99 > 1/2$), and collapse deterministically to one majority action under cyclic population preferences instead of preserving diversity (`11-12.txt`, Pages 24–26/85).

## Source: `research/deep-surveys/08-rl-for-diffusion-and-sim2real-robotics.md`

# Deep Survey 08: RL for Diffusion Models and Sim-to-Real Robotics

## Evidence Pinning
- **Primary local course sources:**
  - `raw-material/auto-ingested/13.txt` (SHA-256: `8dc0631a75890e36513a37822d19bfc44883ca413961a89ba01f5beb37a05d80`, `complete_source_read`, 42 pages, Lecture 13: *Reinforcement Learning for Diffusion Models*, Aviv Rosenberg, Google Research).
  - `raw-material/auto-ingested/14.txt` (SHA-256: `cf83937602e36ec0ed1e1cb817b468b0ecc56a87ed8bc4e5b1a5212199c7b3b4`, `complete_source_read`, 49 pages, Lecture 14: *From RL to robotics: A hands-on crash course in making robots move*).
- **Primary local frontier sources:**
  - `raw-material/frontier-sources/rl-for-diffusion-post-training.md` (SHA-256: `274dae621dadde8c0277cb01060134153327fbc4faf2cb5c329d31ada066ee2c`, `complete_source_read`, *RL Post-Training for Diffusion and Flow Models: DDPO, DPOK, Continuous-Time Score RL, FDFO, and Few-Step RL (2023–2026)*).
  - `raw-material/frontier-sources/isaac-lab-sim2real-and-hybrid-data.md` (SHA-256: `d725a52e7aaa188dee0e199d9189e8fce45477a15acbac94333b4ba2d1c5509f`, `complete_source_read`, *NVIDIA Isaac Lab, Sim-to-Real Transfer, Actuator Modeling, and the Hybrid Sim+Real Data Frontier (2025–2026)*).
- **Deterministic Zero-GPU verification lab:** `labs/lab08_rl_for_diffusion_and_sim2real_robotics.py` (`simulate() -> dict`, verified metrics archived in `data/exports/lab-verification-results.json`).
- **Fundamental Limit:** `boundary_constraint` (coupled with `feedback_or_delay` in multi-step denoising and `sample_support` in real hardware rollouts). Both generative diffusion post-training and physical robotic control operate inside strict manifold and physics boundaries: pushing a diffusion generator past its pretrained realism manifold collapses outputs into reward-hacking noise, while pushing a robot policy outside joint, contact, actuator-latency, or material-physics support causes immediate hardware instability and sim-to-real failure (`13.txt`, Pages 8, 28/42; `14.txt`, Pages 12–18, 33–36/49; `rl-for-diffusion-post-training.md`, Section 4; `isaac-lab-sim2real-and-hybrid-data.md`, Section 4).

---

# Part I: RL for Diffusion & Flow Post-Training

## 1.1 From Density Mimicry to Reward Alignment
Standard diffusion models learn to reverse a fixed Gaussian noising Markov chain $q(x_t \mid x_0)$ by minimizing a simplified Evidence Lower Bound (ELBO) that reduces to weighted MSE noise prediction, $w_t \|\varepsilon - \varepsilon_\theta(x_t, t)\|^2$ (`13.txt`, Pages 10–15/42). Because maximum-likelihood pretraining learns $P(\text{data})$, prompting only selects a conditional slice of the average training distribution (`13.txt`, Pages 7–8, 16/42). It cannot directly optimize downstream objectives that are external, rare in the training corpus, or non-differentiable—such as aesthetic quality, safety constraints, OCR text legibility, object-counting VLM judges, JPEG compressibility, or collision-free robot action trajectories (`13.txt`, Pages 5–7/42).

The post-training objective shifts from $P(\text{data})$ to the KL-tilted distribution $P(\text{data} \mid \text{high reward})$ (`13.txt`, Pages 8, 20/42):
$$p^*(x_0 \mid c) \;\propto\; p_{\text{ref}}(x_0 \mid c)\,\exp\!\left(\frac{r(x_0, c)}{\beta}\right)$$
where $\beta > 0$ controls the trade-off between maximizing reward $r(x_0, c)$ and remaining inside the pretrained realism manifold $p_{\text{ref}}$ (`13.txt`, Page 8/42).

## 1.2 The Denoising MDP Trick and Its Two Structural Bottlenecks
Although text-to-image generation is semantically a one-step contextual bandit (prompt $c \to$ image $x_0 \to$ reward $r$), the marginal likelihood $p_\theta(x_0 \mid c)$ is intractable (`13.txt`, Pages 18, 29/42). Casting the $T$-step reverse denoising chain as a finite-horizon Markov Decision Process (MDP) restores exact, tractable per-step Gaussian log-likelihoods (`13.txt`, Pages 18–19/42):
- **State:** $s_t = (c, t, x_t)$; **Initial state:** $c \sim p(c), \; x_T \sim \mathcal{N}(0, I)$.
- **Action:** $a_t = x_{t-1}$ drawn from the Gaussian policy $\pi_\theta(a_t \mid s_t) = \mathcal{N}(\mu_\theta(x_t, t, c), \sigma_t^2 I)$.
- **Transition:** Deterministic $s_{t-1} = (c, t-1, a_t)$.
- **Reward:** Terminal-only $r(x_0, c)$ at $t = 0$, and $0$ at all intermediate steps $t > 0$.

This formulation exposes two massive RL bottlenecks (`13.txt`, Page 21/42):
1. **Extreme Reward Sparsity (`feedback_or_delay`):** Scalar feedback arrives only after ~50 sequential denoising steps (or 10
