# nvidia-rl-for-real-concepts-research — Why does giving a classic route planner a learned first draft cut search time tenfold?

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
2. **Supervised Learning (Imitation):** Trains a neural network on solver-generated optimal or near-optimal tours (`09.txt`, Page 4/17). Two barriers arise immediately: labeled solutions for large NP-hard instances are expensive to compute, and pure imitation cannot exceed its teacher without additional exploration (`09.txt`, Page 5/17).
3. **Generative Models:** Energy-based and diffusion models—such as **DIFUSCO** (Gaussian edge diffusion, Sun & Yang, NeurIPS 2023)—propose candidate edge heatmaps and rely on a downstream decoding step to enforce a valid tour (`09.txt`, Page 4/17).
4. **Reinforcement Learning (RL):** Removes the need for labeled optimal solutions, optimizes route cost directly (making it possible to surpass a heuristic teacher), naturally matches sequential route construction, and adapts to custom constraint variants through the environment (`09.txt`, Page 5/17). The price of label-free optimization is steep: RL is data-hungry and compute-intensive, suffers from long-horizon credit assignment and high-variance gradients, and can be unstable to train (`09.txt`, Page 5/17).

### 2.1 Why Policy Gradients Beat Value-Based RL on Routing
Within RL, Lecture 09 draws a sharp theoretical and practical boundary between value-based and policy-gradient methods (`09.txt`, Page 6/17):
- **The NP-Hardness Trap for Value Functions:** Learning an exact optimal value function $V^*(s)$ or $Q^*(s, a)$ for TSP or CVRP is equivalent to solving an NP-hard problem in polynomial time (`09.txt`, Page 6/17).
- **`argmax` Instability and Compounding Errors:** Q-value methods are highly sensitive to `argmax` discontinuities whenever competing next-stop values are close. Across a multi-hundred-step tour, small value approximation errors compound and destabilize training (`09.txt`, Page 6/17).
- **Direct Policy Gradients (REINFORCE / PPO / GRPO):** Following Nazari et al. (NeurIPS 2018), constructive neural routers parameterize the next-stop policy $\pi_\theta(a \mid s)$ directly using a **Graph Neural Network (GNN)** or **Attention Model** (`09.txt`, Pages 9–10/17). Updates follow the policy gradient rule:
  $$\theta_{k+1} \leftarrow \theta_k + \alpha \nabla \log \pi_{\theta_k}(s, a)\,\bigl(R_{t:T} - V_{\phi_k}(s)\bigr)$$
  increasing the probability of choosing stop $a$ whenever the realized return $R_{t:T}$ exceeds the baseline $V_{\phi_k}(s)$ (`09.txt`, Page 10/17). Because training an accurate critic $V_\phi(s)$ is itself hard on combinatorial states, critic-free workarounds such as a **sampled group-relative rollout baseline (GRPO)** are used to reduce variance without fitting a separate value network (`09.txt`, Page 6/17).

---

## 3. Comprehensive Trade-Off Matrix: EARLI vs. Standalone RL vs. Classical Solvers

Both Lecture 09 (`09.txt`, Pages 11–16/17) and the frontier synthesis (`mvmoe-combinatorial-vrp-and-ilp-rl.md`, Sections 1–3) converge on an honest production conclusion: when asked *"Does a trained RL model beat a SOTA solver?"*, the answer is **"No. But sometimes it does."** (`09.txt`, Page 11/17). The table below synthesizes the exact operational trade-offs across the five major solver families documented in the pinned sources.

| Solver Paradigm | Representative Systems | How It Uses Data vs. Compute | Optimality / Quality Profile | Latency & Wall-Clock Scaling | Constraint & Distribution Generalization | Primary Failure Mode |
|---|---|---|---|---|---|---|
| **Exact MILP Solvers** | Gurobi (`mvmoe-combinatorial-vrp-and-ilp-rl.md`, Sec. 3) | Pure compute (branch-and-cut, LP relaxations); zero cross-instance learning | Provably optimal on small-to-medium structured ILPs | Struggles to find competitive feasible routes on medium/large CVRP within tight 1-minute budgets | Exact enforcement of arbitrary linear constraints | Combinatorial explosion; cut accumulation slows every LP solve |
| **General-Purpose Classical Metaheuristics** | OR-Tools (`mvmoe-combinatorial-vrp-and-ilp-rl.md`, Sec. 3) | Pure compute from generic heuristics; solves each instance from scratch | Can still leave **>5% optimality gaps** vs. Best-Known Solutions (BKS) on CVRPLIB under 1-minute budgets | Moderate; scales reliably to hundreds of stops | Broad built-in routing constraint library | Slower convergence than specialized GPU/HGS engines; cold start every instance |
| **Specialized SOTA Metaheuristics** | Genetic Algorithms (GA), HGS, LKH3, Hexaly, NVIDIA `cuOpt` (`09.txt`, pp. 8, 12; `mvmoe`, Sec. 3) | Pure compute; starts from random solutions and refines iteratively | State-of-the-art final route quality given seconds to minutes of search | Fast on GPU (`cuOpt`), but wastes early search generations repairing random starts | High constraint flexibility; no distribution shift | Cold-start search tax on every repeated daily instance |
| **Standalone End-to-End Neural RL** | Nazari et al. (NeurIPS 2018), Attention/GNN policies, MVMoE (`09.txt`, pp. 9–11; `mvmoe`, Sec. 1) | Pure amortized data (trained offline on instance distribution); minimal inference compute | Wins mainly on smaller problems, ultra-short runtimes, or exotic setups; trails SOTA on large standard CVRP | Sub-second forward pass | Brittle single-variant policies unless multi-task MoE (MVMoE) is used | Long-horizon credit assignment, weak critic baselines, single bad decision ruins tour |
| **Hybrid Solver-in-the-Loop RL** | **EARLI** (Greenberg et al., 2025), Learned ILP Cut Removal (Puigdemont et al., 2024) (`09.txt`, pp. 13–16; `mvmoe`, Sec. 2–3) | **RL leverages data** (warm start / cut pruning); **Classical solver leverages compute** (local search / branch-and-cut) | Matches or improves SOTA final route cost while preserving solver feasibility guarantees | **Up to 10× faster** to equal cost on 256 × 500-customer Brazil instances (`09.txt`, p. 15) | Generalizes across solvers beyond `cuOpt`, across new distributions, and to ~50% larger ILPs | Overhead of training policy; degraded warm start if deployment map diverges drastically from training distribution |

---

## 4. Deep Dive on Failure Modes in Neural Combinatorial Optimization

Understanding *why* standalone RL underperforms classical metaheuristics on large CVRP instances clarifies every engineering fix introduced in Lecture 09 and the 2024–2026 frontier literature.

### 4.1 Reward Sparsity and Long-Horizon Credit Assignment
In sequential CVRP construction (`09.txt`, Page 9/17), the environment returns:
- Negative distance traveled at each step, and
- A large negative penalty for every new vehicle dispatched (every depot return).

The vehicle penalty is severely **sparse and delayed**: an extra vehicle penalty can arrive **hundreds of steps after** the loose capacity-packing decisions that caused the truck to fill inefficiently (`09.txt`, Page 14/17). Combined with trajectories spanning 500 customer visits (`09.txt`, Pages 11, 15/17), standard policy gradients face a severe **reward association problem**: a noisy critic or rollout baseline cannot isolate which specific edge choices separated a good tour from a mediocre tour when cost gaps between near-optimal routes are tiny (`09.txt`, Page 11/17).

**Verified Fix — Unused-Capacity Reward Shaping (`09.txt`, Page 14/17):** Instead of waiting for a sparse extra-vehicle penalty at the end of a long trajectory, Lecture 09 shapes the reward by **penalizing unused vehicle capacity** whenever a route closes. This densifies the signal and directly improves the Pareto frontier between vehicle count and total travel distance (`09.txt`, Page 14/17).

### 4.2 Single-Decision Fragility and Infeasibility Masking
In combinatorial routing, **a single misplaced decision can ruin an entire solution** (`09.txt`, Page 11/17)—for example, skipping a nearby customer and forcing an extra cross-city trip or an extra truck later in the rollout. Moreover, constructive policies must enforce hard feasibility constraints at every step via **action masking** (masking out already-visited customers and any customer whose demand exceeds the vehicle's remaining load, forcing a depot return when no feasible customer remains). While masking guarantees syntactically feasible CVRP tours, it creates a subtle trap: when real-world logistics add asymmetric road-network matrices, time windows, backhauls, open routes, or route-duration limits (`mvmoe-combinatorial-vrp-and-ilp-rl.md`, Sections 1, 4), naive step-by-step masking can still steer the vehicle into a dead-end state where remaining stops are unreachable without violating business SLAs.

### 4.3 Size Generalization and the Synthetic-to-Real Distribution Gap
Academic neural combinatorial optimization (NCO) papers routinely train and evaluate on small synthetic Euclidean graphs (50–100 nodes) with uniform random coordinates (`mvmoe-combinatorial-vrp-and-ilp-rl.md`, Section 4). Production delivery networks have hundreds to thousands of clustered stops, asymmetric street-network distances, and non-uniform demand profiles (`09.txt`, Page 14/17; `mvmoe-combinatorial-vrp-and-ilp-rl.md`, Section 4). A policy trained solely on uniform synthetic instances suffers sharp performance degradation on real urban geography. Lecture 09 resolves this directly by **deriving training problems from real delivery data in Rio de Janeiro** and parallelizing both the VRP environment simulation and the neural policy forward/backward pass to overcome the on-policy data-collection compute bottleneck (`09.txt`, Page 14/17).

### 4.4 The Single-Variant Trap and Multi-Task MoE Generalization (MVMoE)
Early NCO models trained a separate network for every VRP variant (CVRP vs. VRPTW vs. OVRP), making them brittle whenever business constraints shifted (`mvmoe-combinatorial-vrp-and-ilp-rl.md`, Section 1). **MVMoE** (Zhou et al., arXiv:2405.01029, May 2024) addresses this by replacing dense feed-forward blocks inside a Transformer routing solver with **Mixture-of-Experts (MoE)** layers governed by a **hierarchical gating mechanism** (`mvmoe-combinatorial-vrp-and-ilp-rl.md`, Section 1). This expands routing capacity across constraint combinations without proportionally increasing per-step inference compute, improving zero-shot generalization across **10 unseen VRP variants** composed from training attributes and outperforming standard token-level gating on out-of-distribution instances (`mvmoe-combinatorial-vrp-and-ilp-rl.md`, Section 1).

---

## 5. Solver-in-the-Loop Hybrids: EARLI and Learned ILP Cut Removal

Rather than fighting classical solvers head-on, the highest-leverage architecture in both industrial routing and exact integer programming embeds RL *inside* classical search.

### 5.1 EARLI: Evolutionary Algorithm with RL Initialization (Greenberg et al., 2025)
Lecture 09 introduces **EARLI** (`09.txt`, Pages 12–16/17), which cleanly separates the strengths of learning and search:
1. **RL leverages historical data:** On a fresh instance, the trained policy constructs a diverse, distribution-aware population of feasible tours in parallel—skipping the early search phase where random-start Genetic Algorithms burn compute untangling obvious geographic crossings (`09.txt`, Page 13/17).
2. **GA leverages test-time compute:** The classical evolutionary engine (such as NVIDIA `cuOpt` or other GA backends) takes over to polish local stop orderings, repair single-decision detours, and push toward SOTA cost (`09.txt`, Pages 13, 16/17).

**Verified Empirical Results (`09.txt`, Pages 15–16/17):**
- Evaluated on **256 instances × 500 customers in Brazil**, EARLI reaches the **same solution costs up to 10× faster** than randomly initialized GA (`09.txt`, Page 15/17).
- EARLI improves **multiple solvers beyond `cuOpt`**, generalizes to **new problem distributions**, and learns effectively **even with few training instances** (`09.txt`, Page 16/17).

### 5.2 Academic Counterpart: Learning to Remove Cuts in Exact ILP Solvers
A parallel academic breakthrough embeds learned policies inside exact branch-and-cut solvers (`mvmoe-combinatorial-vrp-and-ilp-rl.md`, Section 2). In classical cutting-plane methods, iteratively adding Gomory cuts tightens the LP relaxation, but keeping every cut causes the constraint matrix to balloon and slows each LP solve. **Puigdemont, Skoulakis, Chrysos, and Cevher** (*Learning to Remove Cuts in Integer Linear Programming*, arXiv:2406.18781, Jun 2024) invert cut selection: they add all candidate Gomory cuts per iteration and use a lightweight learned policy (an MLP trained via imitation on LP bound-difference features) to **remove** outdated or low-impact cuts while enforcing a strict monotonic objective-improvement constraint ($c^\top x \ge \lceil c^\top x_k^* \rceil$) (`mvmoe-combinatorial-vrp-and-ilp-rl.md`, Section 2). Across four of five ILP benchmarks (packing, bin-packing, production planning, and set cover), learned cut removal achieved higher **Mean Integral Gap Closure (IGC)** in fewer iterations than both expert heuristics and ML cut-addition baselines, and generalized to unseen instances **~50% larger** than training instances (with comparable performance on Max Cut) (`mvmoe-combinatorial-vrp-and-ilp-rl.md`, Section 2).

---

## 6. Deterministic Zero-GPU Verification (`lab05`)

To verify the core mechanisms of Lecture 09 without requiring a GPU or proprietary `cuOpt` binary, [`labs/lab05_rl_for_combinatorial_optimization_and_vrp.py`](../../labs/lab05_rl_for_combinatorial_optimization_and_vrp.py) implements a deterministic 36-customer, 6-cluster urban CVRP benchmark (capacity $Q = 20$, vehicle penalty $= 25.0$) comparing:
1. **Unshaped standalone REINFORCE policy** (`_train_policy(..., use_capacity_shaping=False)`),
2. **Capacity-shaped standalone REINFORCE policy** (`_train_policy(..., use_capacity_shaping=True)` with an unused-capacity penalty of $0.9 \times \text{unused\_cap}$),
3. **Randomly initialized Genetic Algorithm** (180 generations, 2-opt segment reversal and swap mutations), and
4. **EARLI** (the same deterministic GA initialized from 16 stochastic rollouts of the capacity-shaped RL policy, measuring generations needed to reach 97% of standalone RL cost).

### Verified `lab05` Output (`data/exports/lab-verification-results.json`)

| Metric | Verified Value | Mechanism Confirmed |
|---|---:|---|
| `standalone_rl_unshaped_cost` | `421.69` | Baseline sequential policy with sparse vehicle penalty |
| `standalone_rl_shaped_cost` | `419.76` | Unused-capacity reward shaping improves standalone routing cost |
| `random_ga_final_cost` | `415.05` | Classical GA beats standalone RL given full 180-generation budget |
| `earli_ga_final_cost` | `390.80` | **EARLI beats both standalone RL and random-start GA** |
| `random_ga_gens_to_target` | `174.5` | Random-start GA spends ~175 generations repairing poor initial tours |
| `earli_ga_gens_to_target` | `11.2` | RL warm-start reaches target quality in ~11 generations |
| `earli_convergence_speedup_x` | `15.51×` | Reproduces Lecture 09's order-of-magnitude convergence acceleration |

Notice how `lab05` reproduces every qualitative and structural finding from `09.txt`: standalone RL (even with capacity shaping) is beaten by classical GA when GA has enough search time (`419.76` vs. `415.05`), yet seeding that exact GA with RL initializations (EARLI) delivers a **`15.51×` speedup** to target quality and lowers final route cost to **`390.80`**.

---

## 7. Open Fundamental Questions

Lecture 09 closes with two foundational questions that define the next decade of RL for combinatorial optimization (`09.txt`, Page 17/17):
1. **Time- and compute-aware ML formalisms:** Standard supervised learning and RL optimize expected return without explicitly pricing inference wall-clock time. How should **time and compute budgets** be built directly into the objective so a hybrid solver knows *when* to stop constructing and *how much* search compute to allocate?
2. **Generalization toward polynomial average-case time:** Can learned heuristics generalize reliably across solved NP-hard problem families—combining multi-task architectures (like MVMoE) and exact solver subroutines (like learned cut removal)—to approach polynomial average-case runtime on real-world distributions (`09.txt`, Page 17/17; `mvmoe-combinatorial-vrp-and-ilp-rl.md`, Sections 1–2)?

---

# Why does giving a classic route planner a learned first draft cut search time tenfold?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** draft, search, truck, space, detour

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does handing a delivery planner a fast learned first draft beat both pure guessing and pure learned planning?

A classic planner starts from random routes and spends most of its time fixing obvious mistakes. A learned helper sketches a strong first draft in a fraction of a second, so the search starts close to the best answer. Charging a small fee for wasted truck space keeps routes compact and avoids an extra trip later. If the delivery map changes completely and the draft ignores local roads, the planner still needs extra search to undo a bad detour.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** EARLI replaces random initial populations in a Genetic Algorithm (GA) with routes constructed by a Policy-Gradient RL model (GNN/Attention) trained on real delivery distributions with an unused-capacity shaping penalty.
2. **Why it helps:** Starting evolutionary search from distribution-aware RL tours skips hundreds of early generations spent repairing random crossings, while penalizing unused truck capacity gives dense step-level feedback before a sparse extra-vehicle depot penalty arrives.
3. **Why that matters:** It directly reduces the waiting_or_movement limit: trucks avoid wasted miles and extra depot returns, and the solver avoids burning wall-clock search time rediscovering basic geographic clusters from scratch on every 500-customer instance.
4. **Simple picture:** Imagine planning a 500-stop delivery day: instead of throwing pins on a map at random and swapping them for an hour, an experienced dispatcher sketches a clean neighborhood grouping in two seconds, and a careful editor polishes the street-by-street order.
5. **What would disprove it:** If randomly initialized GA and RL-initialized GA (EARLI) reach the same total route cost in the same wall-clock time on held-out 500-customer delivery instances, or if removing the unused-capacity penalty does not worsen the vehicle-count versus distance tradeoff, the causal explanation is falsified.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A chess player who knows opening theory starts the middlegame in a strong position and spends clock time calculating deep tactics, whereas a player who opens with random moves wastes most of the game recovering.
- **Where the analogy breaks:** In chess, an opponent actively punishes every move; in Capacitated Vehicle Routing, customer locations and demands are fixed for the instance, and the hard constraint is strict truck capacity across hundreds of sequential stops.
- **Boundary / counterexample:** Standalone RL rarely beats SOTA Genetic Algorithms on large standard CVRP instances given sufficient runtime; RL's advantage appears when paired as an initializer for search, under tight time budgets, or on exotic routing variants.
- **Transfer puzzle:** A hospital scheduling team assigns 400 surgeries to operating rooms each week. Their classic room-swapping optimizer starts from random schedules and takes two hours to settle, while a pure learned scheduler finishes in one second but occasionally double-books a recovery wing. *How should the hospital combine both tools, and what intermediate penalty prevents wasting an entire extra operating room?*
  - *Strong answer:* Use the learned scheduler to generate a valid first-draft population that seeds the room-swapping optimizer, and penalize unused room-block slack during training so the draft packs rooms tightly before search polishes conflicts.
  - *Common misconception:* Assumes training a larger learned model alone will eliminate all scheduling conflicts without needing search, or that random initialization converges just as fast.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Capacitated Vehicle Routing Problem (CVRP)** (planning delivery stops for trucks with fixed load limits to minimize vehicles first and distance second), **EARLI (Evolutionary Algorithm with RL Initialization)** (using a learned first draft to seed a classic route-swapping search), **Policy Gradient (REINFORCE / PPO / GRPO)** (adjusting the next-stop choice probabilities directly from route outcomes instead of estimating exact values for every possible tour), **Unused-Capacity Reward Shaping** (charging a small immediate fee for empty truck space so the planner does not trigger an extra truck hundreds of steps later)
- **Source:** `research/deep-surveys/05-rl-for-combinatorial-optimization-and-vrp.md` (SHA-256: `6f67261d5b5617d3…`)
- **What proof does not establish:** Lecture 09 demonstrates 10x faster convergence to equal cost on 256 Brazilian 500-customer CVRP instances, but does not prove polynomial average-case optimality for arbitrary NP-hard problems or guarantee that standalone RL beats mature solvers at long runtimes.
