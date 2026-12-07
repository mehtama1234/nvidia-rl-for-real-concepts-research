# Deep Survey 05: RL for Combinatorial Optimization and Vehicle Routing (VRP)

## Evidence Pinning
- **Primary local source:** `raw-material/auto-ingested/09.txt` (SHA-256: `832ea109a8dafb39e199eaada22d8559414dddd30398806442aa3aed9cdfb9db`, `complete_source_read`, 17 pages, Lecture 09: *RL & Optimization*).
- **Fundamental Limit:** `waiting_or_movement` — every routing solver faces a physical travel-and-search bottleneck: trucks must physically move across constrained capacities without wasting miles or extra depot returns, while classical search solvers burn wall-clock time exploring from random starts on every fresh instance.

---

## 1. Inverting the Optimization Question: From TSP to CVRP
Machine learning typically uses optimization to fit model weights; Lecture 09 inverts the question: given a combinatorial optimization problem, can a learned policy construct solutions directly (`09.txt`, Page 2/17)?

- **Traveling Salesman Problem (TSP):** Choose a visit order over nodes to minimize total distance—an NP-hard problem (`09.txt`, Page 3/17).
- **Capacitated Vehicle Routing Problem (CVRP):** Extends TSP with limited vehicle capacity, requiring multiple vehicles returning to a depot (`09.txt`, Pages 7–8/17). The hierarchical objective is first to minimize the number of vehicles and then to minimize total distance (`09.txt`, Page 7/17).
- **Economic scale:** U.S. freight transportation costs exceed $1,000B annually, so a 1% routing improvement is worth over $10B—the industrial motivation behind NVIDIA's `cuOpt` solver (`09.txt`, Page 8/17).

---

## 2. Why RL Over Classical Solvers, Supervised Learning, and Value Methods
Lecture 09 compares four paradigms for combinatorial routing (`09.txt`, Pages 4–6/17):

1. **Classical solvers (Genetic Algorithms, local search):** Remain state-of-the-art in final solution quality, but solve every instance from scratch (`09.txt`, Page 4/17, Page 12/17).
2. **Supervised learning & generative models:** Imitation learns from solver-generated labels, which are expensive to compute and cap the policy at teacher quality unless paired with extra exploration. Generative models such as DIFUSCO (Gaussian edge diffusion, Sun & Yang, NeurIPS 2023) propose candidate edge distributions and rely on decoding to enforce a valid tour (`09.txt`, Pages 4–5/17).
3. **Why RL:** RL requires no labeled solutions, optimizes route cost directly (allowing improvement over a teacher), matches sequential route construction, and adapts to problem variants via the environment (`09.txt`, Page 5/17). Its drawbacks are high data/compute demand, long-horizon credit assignment, high-variance gradients, and training instability (`09.txt`, Page 5/17).
4. **Why Policy Gradient beats Value-Based RL here:**
   - Learning an exact optimal value function for TSP/CVRP is equivalent to solving an NP-hard problem in polynomial time (`09.txt`, Page 6/17).
   - Q-value methods suffer from `argmax` instability when competing action values are close, and small value errors compound over long trajectories (`09.txt`, Page 6/17).
   - Policy-gradient methods (REINFORCE / PPO) over Graph Neural Networks or Attention Models learn the next visit directly, using either a critic baseline or a critic-free group-relative rollout baseline (GRPO) (`09.txt`, Pages 6, 10/17).

---

## 3. RL Formulation for VRP and Why Standalone RL Falls Short
Following Nazari et al. (NeurIPS 2018), VRP is formulated as sequential route construction (`09.txt`, Pages 9–10/17):
- **Reward:** negative distance traveled plus a negative penalty for each new vehicle (depot visit) (`09.txt`, Page 9/17).
- **Policy update:** $\theta_{k+1} \leftarrow \theta_k + \alpha \nabla \log \pi_{\theta_k}(s, a)\,(R_{t:T} - V_{\phi_k}(s))$, increasing the probability of action $a$ whenever realized return $R$ exceeds the predicted baseline $V(s)$ (`09.txt`, Page 10/17).

**Does standalone RL beat a SOTA solver?** The lecture answers bluntly: *"No. But sometimes it does."* (`09.txt`, Page 11/17). Standalone RL wins mainly on smaller problems, very short runtime budgets, or exotic problem variants. On large standard CVRP instances, it struggles because:
- **Long trajectories** create severe reward-association (credit assignment) difficulty.
- **Poor critic/baseline estimates** fail to resolve small cost gaps between near-optimal tours.
- **Fragility:** a single bad routing decision can ruin an entire solution (`09.txt`, Page 11/17).

---

## 4. Hybridizing Data and Compute: EARLI (AI-Initialized Genetic Algorithms)
Rather than replacing Genetic Algorithms (GA), Lecture 09 introduces **EARLI (Evolutionary Algorithm with RL Initialization)** (Greenberg et al., 2025) (`09.txt`, Pages 12–13/17):
- **Role of RL (leverage data):** Generate strong, distribution-aware initial populations quickly instead of starting GA from random routes.
- **Role of GA (leverage compute):** Iteratively refine those RL-seeded solutions using local search and evolutionary operators (`09.txt`, Page 13/17).

### Engineering Challenges Solved in Practice (`09.txt`, Page 14/17)
1. **Sim-to-real distribution gap:** Synthetic random instances differ from real logistics; problems were derived from real delivery data in Rio de Janeiro.
2. **Compute bottleneck in on-policy RL:** Parallelized both the VRP environment simulation and the neural policy evaluation.
3. **Sparse vehicle-count penalty:** A new-vehicle penalty can arrive hundreds of steps after the capacity decisions that caused it. Shaping the reward by **penalizing unused vehicle capacity** densified the signal and improved the vehicles-versus-cost tradeoff (`09.txt`, Page 14/17).

### Verified Benchmark Highlights (`09.txt`, Pages 15–16/17)
- Evaluated on **256 instances × 500 customers in Brazil**, EARLI reaches the **same solution costs up to 10× faster** than randomly initialized GA (`09.txt`, Page 15/17).
- Generalizes across solvers beyond NVIDIA `cuOpt`, generalizes to new instance distributions, and learns effectively even from few training instances (`09.txt`, Page 16/17).

---

## 5. Open Fundamental Questions
Lecture 09 closes by highlighting optimization as a clean, fast test-bed where actions are discrete bit/edge choices and a 1% gain carries immense economic value (`09.txt`, Page 17/17). Two open questions stand out:
1. How should **time and compute budgets** be incorporated directly into the ML formalism?
2. Can learned heuristics generalize across solved NP-hard problem families to achieve reliable polynomial average-case time (`09.txt`, Page 17/17)?
