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
- **Source:** `research/deep-surveys/05-rl-for-combinatorial-optimization-and-vrp.md` (SHA-256: `e07674cb0bab8cb7…`)
- **What proof does not establish:** Lecture 09 demonstrates 10x faster convergence to equal cost on 256 Brazilian 500-customer CVRP instances, but does not prove polynomial average-case optimality for arbitrary NP-hard problems or guarantee that standalone RL beats mature solvers at long runtimes.
