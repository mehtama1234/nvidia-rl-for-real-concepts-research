# Why does giving a classic route planner a learned first draft cut search time tenfold? — Clean Companion Writeup

> **Domain:** `nvidia-rl-for-real-concepts-research` · **Fundamental Limit:** `waiting_or_movement` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does handing a delivery planner a fast learned first draft beat both pure guessing and pure learned planning?

A classic planner starts from random routes and spends most of its time fixing obvious mistakes. A learned helper sketches a strong first draft in a fraction of a second, so the search starts close to the best answer. Charging a small fee for wasted truck space keeps routes compact and avoids an extra trip later. If the delivery map changes completely and the draft ignores local roads, the planner still needs extra search to undo a bad detour.

## 2. Cause-and-Effect Chain
1. **What changed:** EARLI replaces random initial populations in a Genetic Algorithm (GA) with routes constructed by a Policy-Gradient RL model (GNN/Attention) trained on real delivery distributions with an unused-capacity shaping penalty.
2. **Why it helps:** Starting evolutionary search from distribution-aware RL tours skips hundreds of early generations spent repairing random crossings, while penalizing unused truck capacity gives dense step-level feedback before a sparse extra-vehicle depot penalty arrives.
3. **Why that matters:** It directly reduces the waiting_or_movement limit: trucks avoid wasted miles and extra depot returns, and the solver avoids burning wall-clock search time rediscovering basic geographic clusters from scratch on every 500-customer instance.
4. **Simple picture:** Imagine planning a 500-stop delivery day: instead of throwing pins on a map at random and swapping them for an hour, an experienced dispatcher sketches a clean neighborhood grouping in two seconds, and a careful editor polishes the street-by-street order.
5. **What would disprove it:** If randomly initialized GA and RL-initialized GA (EARLI) reach the same total route cost in the same wall-clock time on held-out 500-customer delivery instances, or if removing the unused-capacity penalty does not worsen the vehicle-count versus distance tradeoff, the causal explanation is falsified.

## 3. Analogy & Where It Breaks
- **Familiar example:** A chess player who knows opening theory starts the middlegame in a strong position and spends clock time calculating deep tactics, whereas a player who opens with random moves wastes most of the game recovering.
- **Where it breaks:** In chess, an opponent actively punishes every move; in Capacitated Vehicle Routing, customer locations and demands are fixed for the instance, and the hard constraint is strict truck capacity across hundreds of sequential stops.

## 4. Active-Recall Transfer Check
- **Scenario:** A hospital scheduling team assigns 400 surgeries to operating rooms each week. Their classic room-swapping optimizer starts from random schedules and takes two hours to settle, while a pure learned scheduler finishes in one second but occasionally double-books a recovery wing.
- **Question:** *How should the hospital combine both tools, and what intermediate penalty prevents wasting an entire extra operating room?*
- **Strong answer:** Use the learned scheduler to generate a valid first-draft population that seeds the room-swapping optimizer, and penalize unused room-block slack during training so the draft packs rooms tightly before search polishes conflicts.
- **Common misconception:** Assumes training a larger learned model alone will eliminate all scheduling conflicts without needing search, or that random initialization converges just as fast.
