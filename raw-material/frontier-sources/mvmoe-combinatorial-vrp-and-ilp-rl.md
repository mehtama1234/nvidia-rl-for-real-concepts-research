# Multi-Task Neural VRP Solvers (MVMoE), Learning to Remove ILP Cuts, and Classical Solver Trade-Offs (2024–2026)

- **Lenses Covered:** Academia, Industrial Lab, Industry Production Reality
- **Primary Verified Sources:**
  - Zhou et al., *MVMoE: Multi-Task Vehicle Routing Solver with Mixture-of-Experts*, arXiv:2405.01029 (`https://arxiv.org/abs/2405.01029`, May 2024)
  - Puigdemont, Skoulakis, Chrysos, and Cevher, *Learning to Remove Cuts in Integer Linear Programming*, arXiv:2406.18781 (`https://arxiv.org/abs/2406.18781`, Jun 2024)
  - Classical vs. Neural Solver Benchmarks: OR-Tools, Gurobi, and Hexaly CVRPLIB evaluations (`https://www.hexaly.com/benchmarks/hexaly-vs-gurobi-capacitated-vehicle-routing-problem-cvrp`, Jul 2026) and EARLI / NVIDIA cuOpt hybrid-solver results (`raw-material/auto-ingested/09.txt`, pp. 11–16)
- **Course Anchors:** `raw-material/auto-ingested/09.txt` (*RL & Optimization*, pp. 1–17)

---

## 1. Industrial Lab Signal: Unified Multi-Task Neural VRP Solvers (MVMoE)

- **The Single-Variant Trap:** Early neural combinatorial optimization (NCO) solvers trained a separate neural network for each Vehicle Routing Problem (VRP) variant (e.g., CVRP vs. VRPTW vs. OVRP), making them brittle whenever business constraints change (time windows, backhauls, open routes, duration limits).
- **MVMoE Architecture (arXiv:2405.01029):** Replaces dense feed-forward layers in a Transformer-based routing solver with Mixture-of-Experts (MoE) layers and introduces a **hierarchical gating mechanism**. This increases model capacity across multiple routing constraints without proportionally increasing per-step inference compute.
- **Zero-Shot and OOD Generalization:** Experimentally, MVMoE improves zero-shot generalization across 10 unseen VRP variants composed from combinations of training attributes, and hierarchical gating outperforms standard token-level gating on out-of-distribution problem distributions.

## 2. Academia Signal: Learning Inside Exact Solvers — Removing Cuts in ILP

Rather than trying to replace exact mathematical programming end-to-end, a high-leverage academic line embeds learned policies *inside* branch-and-cut solvers:

- **Learning to Remove Cuts in ILP (arXiv:2406.18781):** Classical cutting-plane methods iteratively add linear inequalities (e.g., Gomory cuts) to tighten the LP relaxation without excluding optimal integer solutions. Retaining every added cut causes constraint sets to grow rapidly, slowing each LP relaxation solve.
- **Mechanism:** Instead of only scoring which cuts to *add*, Puigdemont et al. add all candidate Gomory cuts per iteration and use a learned parametric policy (an MLP trained via imitation learning on LP bound-difference features) to **remove** outdated or low-impact cuts while enforcing a monotonic objective-improvement constraint ($c^\top x \ge \lceil c^\top x_k^* \rceil$).
- **Verified Findings:** Across four of five ILP benchmarks (packing, bin-packing, production planning, and set cover), learned cut removal achieved higher Mean Integral Gap Closure (IGC) in fewer iterations than both expert heuristics and ML-guided cut-addition baselines, and generalized to unseen instances ~50% larger than training instances (with comparable performance on Max Cut).

## 3. Industry Production Signal: Neural Solvers vs. OR-Tools, Gurobi, and Hybrid Accelerators

- **The Latency vs. Optimality Reality (`raw-material/auto-ingested/09.txt`, pp. 11–16):**
  - **Standalone end-to-end RL solvers rarely beat specialized classical metaheuristics (e.g., HGS, LKH3, Hexaly, NVIDIA cuOpt)** when the solver is given seconds to minutes of search time on large, heavily constrained logistics instances.
  - **Exact MILP solvers (Gurobi)** provide optimality proofs on small-to-medium structured ILPs, but on medium/large CVRP instances within tight 1-minute budgets, Gurobi often fails to find competitive feasible routes, while general-purpose OR-Tools can still exhibit >5% optimality gaps against best-known solutions (BKS).
  - **Where RL Wins in Production — Hybrid Acceleration (EARLI):** As shown in Lecture 09 (`raw-material/auto-ingested/09.txt`, pp. 12–16), instead of replacing genetic algorithms or GPU routing engines (like NVIDIA cuOpt), RL generates strong initial solutions or guides search operators inside classical solvers—improving real-world 500-customer Brazilian delivery instances and generalizing across solvers and distributions.

## 4. Gap Diagnosis & Fundamental Limit

- **Fundamental Limit:** `waiting_or_movement` (combinatorial search-time vs. solution-quality frontier under hard real-time dispatch budgets).
- **Gap Diagnosis:** Academic NCO papers frequently benchmark end-to-end neural construction on small synthetic Euclidean graphs (50–100 nodes) with clean uniform coordinates. Real logistics and supply-chain operations have asymmetric road-network matrices, hard feasibility constraints, and hundreds-to-thousands of stops—making **learned solver-in-the-loop hybrids** (cut management, warm-starting, and operator selection) far more deployable than pure end-to-end neural policies.
